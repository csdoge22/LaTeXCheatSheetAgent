"""
Phase 0 main workflow for LaTeX cheat sheet generator.
Orchestrates: generate -> compile -> validate -> refine -> repeat
"""

from pathlib import Path
from cheat_agent.generator.ai_generator import generate
from cheat_agent.compiler.latex_compiler import compile_latex
from cheat_agent.validator.pdf_validator import validate_pdf
from cheat_agent.refiner.refiner import refine
from cheat_agent.utils.helpers import write_text

# Configuration
MAX_ITERATIONS = 3
OUTPUT_DIR = Path("output")
TEX_FILE = OUTPUT_DIR / "cheatsheet.tex"
PDF_FILE = OUTPUT_DIR / "cheatsheet.pdf"

# Sample spec (replace with user input or API later)
spec = {
    "title": "Sample Cheat Sheet",
    "content": ["Item 1", "Item 2", "Item 3"],
}

def main():
    """Run Phase 0 workflow loop."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    latex_source = generate(spec)

    for attempt in range(1, MAX_ITERATIONS + 1):
        print(f"\nIteration {attempt}: Generating PDF...")

        # Save LaTeX to file
        write_text(TEX_FILE, latex_source)

        # Compile LaTeX -> PDF
        success = compile_latex(latex_source, PDF_FILE)
        if not success:
            print("Compilation failed. Stopping.")
            break

        # Validate PDF
        metrics = validate_pdf(PDF_FILE, expected_pages=2)  # Phase 0 stub
        print(f"Validator metrics: {metrics}")

        if metrics["ok"]:
            print("PDF passed validation!")
            break
        else:
            # Apply simple refinement based on metrics or feedback
            feedback = "Adjust content to meet page requirements."
            latex_source = refine(latex_source, feedback)
            print("Applied refinement based on feedback.")

    else:
        print("Max iterations reached. PDF may not meet all criteria.")

    print(f"Final PDF location: {PDF_FILE.resolve()}")


if __name__ == "__main__":
    main()
