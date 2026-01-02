# CLI Todo App Constitution

## 1. Core Principles

*   **Spec-Driven Development (SDD):** All features, bug fixes, and architectural decisions will originate from clear, detailed specifications. No implementation will begin without an approved spec.
*   **No Manual Coding:** All code generation, modification, and deletion will be performed exclusively by automated agents based on approved specifications. Direct manual modification of source code is prohibited.
*   **Python-First:** The application will be developed using Python for all backend logic and CLI interactions.
*   **File-Based Storage:** Task data will be stored persistently in a structured file format (e.g., JSON, YAML, plain text) within the project directory. No external databases or complex data stores will be utilized.

## 2. Development Workflow

1.  **Specification:** New features or changes are defined in a markdown specification document (`specs/<feature-name>/spec.md`).
2.  **Planning:** An architectural plan (`specs/<feature-name>/plan.md`) is created, outlining the technical approach, data structures, and API contracts based on the spec.
3.  **Task Breakdown:** The plan is broken down into small, testable tasks (`specs/<feature-name>/tasks.md`).
4.  **Implementation:** Automated agents generate and modify code based on the approved tasks.
5.  **Verification:** Automated tests ensure the implemented features meet the specification.

## 3. Technology Stack

*   **Language:** Python 3.x
*   **Storage:** Local file system (e.g., JSON or plain text files)
*   **CLI Framework:** (To be decided in `plan.md` if needed, otherwise standard `argparse`)

## 4. Code Quality & Standards

*   **Readability:** Code must be clean, well-structured, and easily understandable.
*   **Modularity:** Components should be loosely coupled and follow single responsibility principle.
*   **Testing:** Comprehensive unit and integration tests are required for all functionality.
*   **Error Handling:** Robust error handling mechanisms must be implemented to provide clear feedback to the user.
*   **Security:** Data handling must be secure, especially regarding file permissions and data integrity.

## 5. Architectural Principles

*   **Simplicity:** Favor straightforward solutions over complex ones.
*   **Maintainability:** Design for easy understanding, modification, and extension.
*   **Consistency:** Maintain a consistent structure, naming, and coding style across the entire codebase.
*   **User Experience (UX):** The CLI should be intuitive and provide clear, concise feedback to the user.