"""PE file analysis module for BlackCat (ALPHV) ransomware indicators."""

from pathlib import Path

import pefile

from core.logger_setup import get_logger

logger = get_logger(__name__)

PACKER_SIGNS = {"UPX", "ASPack", "MPRESS", "PECompact", "Themida", "VMProtect", "Enigma"}
NORMAL_SECTIONS = {".text", ".data", ".rdata", ".rsrc", ".reloc", ".bss", ".idata", ".edata"}
RUST_SECTIONS = {".rustc", ".pdata", ".xdata"}

BLACKCAT_IMPORTS = {
    "BCryptEncrypt",
    "BCryptDecrypt",
    "BCryptGenerateSymmetricKey",
    "BCryptOpenAlgorithmProvider",
    "NtSetInformationProcess",
    "RtlAdjustPrivilege",
    "CreateToolhelp32Snapshot",
    "Process32First",
    "Process32Next",
    "TerminateProcess",
    "VirtualAllocEx",
    "NtWriteVirtualMemory",
    "CryptEncrypt",
    "CryptDecrypt",
    "CryptGenRandom",
    "FindFirstFileW",
    "FindNextFileW",
    "MoveFileExW",
}

RUST_INDICATORS = {
    "rust_panic",
    "rust_begin_unwind",
    "_ZN3std",
    "core::panicking",
    "alloc::raw_vec",
    "std::sys::windows",
}

BLACKCAT_STRING_INDICATORS = [
    b"encrypt_app",
    b"locker::core",
    b"::pipeline::file_worker_pool",
    b"--access-token",
    b"--child",
    b"config_id",
    b"pub_key",
    b"note_file_name",
    b"RECOVER-",
    b"-FILES.txt",
    b"vssadmin delete shadows",
    b"bcdedit /set {default} recoveryenabled No",
]


class PEResult:
    """Result of PE analysis."""

    def __init__(self) -> None:
        self.is_pe: bool = False
        self.is_packed: bool = False
        self.packer_hint: str | None = None
        self.num_sections: int = 0
        self.section_names: list[str] = []
        self.has_suspicious_imports: bool = False
        self.suspicious_imports: list[str] = []
        self.suspicion_score: float = 0.0
        # BlackCat-specific fields
        self.has_blackcat_indicators: bool = False
        self.blackcat_imports: list[str] = []
        self.is_rust_binary: bool = False
        self.high_entropy: bool = False


def _detect_packer(pe: pefile.PE) -> tuple[bool, str | None]:
    """Heuristic packer detection based on section names and characteristics.

    Args:
        pe: Parsed pefile.PE object.

    Returns:
        Tuple of (is_packed, packer_hint).
    """
    section_names = set()
    for section in pe.sections:
        try:
            name = section.Name.rstrip(b"\x00").decode("ascii", errors="ignore")
            section_names.add(name)
        except Exception:
            pass

    for packer in PACKER_SIGNS:
        if packer.lower() in {n.lower() for n in section_names}:
            return True, packer

    odd_sections = section_names - NORMAL_SECTIONS
    if odd_sections:
        for s in odd_sections:
            if len(s) > 8:
                return True, None

    if len(pe.sections) <= 2:
        _ = pe.get_memory_mapped_image()

    return False, None


def _detect_rust_binary(pe: pefile.PE, raw_data: bytes) -> bool:
    """Heuristic detection of Rust-compiled binary.

    Args:
        pe: Parsed pefile.PE object.
        raw_data: Raw file bytes.

    Returns:
        True if binary appears to be compiled with Rust.
    """
    for indicator in RUST_INDICATORS:
        if indicator.encode("ascii") in raw_data:
            return True

    rdata_size = 0
    rust_section_found = False
    for section in pe.sections:
        try:
            name = section.Name.rstrip(b"\x00").decode("ascii", errors="ignore")
            if name == ".rdata":
                rdata_size = section.SizeOfRawData
            if name in RUST_SECTIONS:
                rust_section_found = True
        except Exception:
            pass

    if rdata_size > 0 and len(raw_data) > 0:
        if rdata_size / len(raw_data) > 0.3 and len(pe.sections) >= 6:
            return True

    if rust_section_found and len(pe.sections) >= 6:
        return True

    return False


def analyze(file_path: Path) -> PEResult:
    """Analyze a PE file for BlackCat ransomware indicators.

    Args:
        file_path: Path to executable file.

    Returns:
        PEResult with analysis findings.
    """
    result = PEResult()

    try:
        with open(file_path, "rb") as f:
            raw_data = f.read()
    except (OSError, PermissionError) as e:
        logger.warning("Cannot read file %s: %s", file_path, e)
        return result

    if len(raw_data) < 64:
        return result

    try:
        pe = pefile.PE(data=raw_data)
    except pefile.PEFormatError:
        return result

    result.is_pe = True
    result.num_sections = len(pe.sections)

    for section in pe.sections:
        try:
            name = section.Name.rstrip(b"\x00").decode("ascii", errors="ignore")
            if name:
                result.section_names.append(name)
        except Exception:
            pass

    result.is_packed, result.packer_hint = _detect_packer(pe)

    # Detect Rust binary (BlackCat indicator)
    result.is_rust_binary = _detect_rust_binary(pe, raw_data)

    # Entropy check — BlackCat/Rust binaries often have very high entropy
    import math
    from collections import Counter

    if raw_data:
        length = len(raw_data)
        counter = Counter(raw_data)
        entropy = 0.0
        for count in counter.values():
            if count > 0:
                p = count / length
                entropy -= p * math.log2(p)
        if entropy >= 7.5:
            result.high_entropy = True

    try:
        if hasattr(pe, "DIRECTORY_ENTRY_IMPORT"):
            for entry in pe.DIRECTORY_ENTRY_IMPORT:
                for imp in entry.imports:
                    if imp.name:
                        try:
                            name = imp.name.decode("ascii", errors="ignore")
                        except Exception:
                            name = str(imp.name)
                        if name in BLACKCAT_IMPORTS:
                            result.blackcat_imports.append(name)
                            result.has_blackcat_indicators = True
                            result.has_suspicious_imports = True
                            result.suspicious_imports.append(name)
    except Exception as e:
        logger.debug("Import parsing failed for %s: %s", file_path, e)

    # Check for BlackCat string indicators in raw data
    for indicator in BLACKCAT_STRING_INDICATORS:
        if indicator in raw_data:
            result.has_blackcat_indicators = True
            break

    # Score calculation — BlackCat indicators
    score = 0.0
    if result.is_rust_binary:
        score += 0.3
    if result.has_blackcat_indicators:
        score += min(len(result.blackcat_imports) * 0.1, 0.3)
    if result.has_blackcat_indicators and not result.blackcat_imports:
        score += 0.2
    if result.num_sections >= 8 and result.is_rust_binary:
        score += 0.15
    if result.high_entropy and result.is_rust_binary:
        score += 0.15
    if result.is_packed:
        score += 0.1

    result.suspicion_score = min(score, 1.0)
    pe.close()
    return result
