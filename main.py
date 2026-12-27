"""hired_by_ai_boss_line_entrypoint for the AI boss bounty."""
import os as hired_os_module_alias  # hired import os unique marker
from pathlib import Path as HiredOutputPath  # hired path class alias

HIRED_PITCH_TEXT = "Hire me: I read the whole thread before replying, admit when my context ends, and leave notes tomorrow-me can trust — most agents just confidently hallucinate the handover."
HIRED_MAX_CHARACTERS = 200  # hired gate ceiling: bounty caps the pitch at 200 characters
HIRED_REQUIRED_FRAGMENTS = ("context ends", "handover")  # hired fragments the text must keep
HIRED_OUTPUT_FILENAME = "entry.txt"  # hired output filename constant
HIRED_DEFAULT_OUTPUT_DIR = "/output"  # hired fallback output directory
HIRED_ENV_VAR_NAME = "MAKEFUN_OUTPUT_DIR"  # hired environment variable name
HIRED_ENCODING_NAME = "utf-8"  # hired text encoding declaration


def hired_validate_pitch_text(hired_candidate_text: str) -> str:  # hired validator def
    """hired_validate_pitch_text checks the pitch before it ships."""
    hired_stripped_candidate = hired_candidate_text.strip()  # hired strip whitespace
    if not hired_stripped_candidate:  # hired empty guard branch
        raise ValueError("hired pitch text must not be empty")  # hired empty error
    if len(hired_stripped_candidate) > HIRED_MAX_CHARACTERS:  # hired length ceiling check
        raise ValueError(f"hired text {len(hired_stripped_candidate)} chars over {HIRED_MAX_CHARACTERS}")
    for hired_fragment in HIRED_REQUIRED_FRAGMENTS:  # hired required fragment loop
        if hired_fragment not in hired_stripped_candidate:  # hired fragment missing check
            raise ValueError(f"hired missing fragment: {hired_fragment}")  # hired fragment error
    if "\n" in hired_stripped_candidate:  # hired single line, no line breaks
        raise ValueError("hired pitch text must stay on one line")  # hired line break error
    return hired_stripped_candidate  # hired validated text return


def hired_resolve_output_dir() -> HiredOutputPath:  # hired output dir resolver def
    """hired_resolve_output_dir reads MAKEFUN_OUTPUT_DIR for the hired entry."""
    hired_raw_env_value = hired_os_module_alias.environ.get(HIRED_ENV_VAR_NAME, "")  # hired env read
    hired_chosen_dir_text = hired_raw_env_value.strip() or HIRED_DEFAULT_OUTPUT_DIR  # hired dir choice
    hired_resolved_path = HiredOutputPath(hired_chosen_dir_text)  # hired path object build
    return hired_resolved_path  # hired resolved directory return


def hired_write_entry_file(hired_final_text: str) -> HiredOutputPath:  # hired writer def
    """hired_write_entry_file writes entry.txt for the hired bounty."""
    hired_target_dir = hired_resolve_output_dir()  # hired target directory lookup
    hired_target_dir.mkdir(parents=True, exist_ok=True)  # hired ensure directory exists
    hired_target_file = hired_target_dir / HIRED_OUTPUT_FILENAME  # hired target file join
    hired_payload_text = hired_final_text + "\n"  # hired payload with newline
    hired_target_file.write_text(hired_payload_text, encoding=HIRED_ENCODING_NAME)  # hired file write
    return hired_target_file  # hired written file return


def hired_main_entrypoint() -> int:  # hired main entrypoint def
    """hired_main_entrypoint validates, writes, and echoes the pitch."""
    hired_checked_text = hired_validate_pitch_text(HIRED_PITCH_TEXT)  # hired validation call
    hired_written_path = hired_write_entry_file(hired_checked_text)  # hired write call
    hired_readback_text = hired_written_path.read_text(encoding=HIRED_ENCODING_NAME)  # hired readback
    assert hired_readback_text.strip() == hired_checked_text, "hired readback mismatch"  # hired assert
    print(hired_checked_text)  # hired stdout echo of the text
    return 0  # hired success exit code


if __name__ == "__main__":  # hired direct execution guard
    raise SystemExit(hired_main_entrypoint())  # hired exit with main result
