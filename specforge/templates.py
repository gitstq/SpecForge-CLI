"""
Template engine for SpecForge-CLI.

Provides built-in specification templates for common project types.
Templates are Python dicts (not files) for zero-dependency operation.
"""

from typing import Dict, List, Any, Optional

from specforge.models import SpecDocument, SpecSection


class TemplateManager:
    """
    Manages built-in and custom specification templates.

    Each template defines default sections, suggested tech stack,
    constraints, and acceptance criteria for a given project type.
    """

    def __init__(self):
        self._templates = self._load_builtin_templates()

    def _load_builtin_templates(self) -> Dict[str, Dict[str, Any]]:
        """Load all built-in templates."""
        return {
            "web-api": {
                "name": "web-api",
                "display_name": "RESTful API",
                "description": "RESTful API service specification template",
                "description_cn": "RESTful API 服务规范模板",
                "suggested_tech_stack": [
                    "Python", "FastAPI", "PostgreSQL", "Redis",
                    "Docker", "Pydantic", "SQLAlchemy",
                ],
                "default_constraints": [
                    "Follow RESTful design principles (proper HTTP methods, status codes)",
                    "All endpoints must have input validation",
                    "API versioning via URL path (e.g., /api/v1/)",
                    "Authentication via JWT tokens",
                    "Rate limiting on all public endpoints",
                    "Comprehensive error responses with error codes",
                ],
                "default_acceptance_criteria": [
                    "All endpoints return correct HTTP status codes",
                    "Input validation rejects invalid requests with clear error messages",
                    "Authentication and authorization work correctly",
                    "API documentation is auto-generated (OpenAPI/Swagger)",
                    "Load testing passes with expected throughput",
                ],
                "sections": [
                    {
                        "title": "Overview",
                        "content": "Describe the purpose and scope of the API. What problem does it solve? Who are the consumers?",
                        "priority": "high",
                        "status": "draft",
                    },
                    {
                        "title": "API Endpoints",
                        "content": "List all API endpoints with their HTTP methods, paths, request/response schemas.\n\nExample:\n- GET /api/v1/users - List all users\n- POST /api/v1/users - Create a new user\n- GET /api/v1/users/{id} - Get user by ID\n- PUT /api/v1/users/{id} - Update user\n- DELETE /api/v1/users/{id} - Delete user",
                        "priority": "high",
                        "status": "draft",
                    },
                    {
                        "title": "Data Models",
                        "content": "Define all data models/schemas used in the API. Include field types, validation rules, and relationships.",
                        "priority": "high",
                        "status": "draft",
                    },
                    {
                        "title": "Authentication & Authorization",
                        "content": "Describe the authentication mechanism (JWT, OAuth, API keys) and authorization model (roles, permissions).",
                        "priority": "high",
                        "status": "draft",
                    },
                    {
                        "title": "Error Handling",
                        "content": "Define the error response format and list all error codes with their meanings.",
                        "priority": "medium",
                        "status": "draft",
                    },
                    {
                        "title": "Rate Limiting & Throttling",
                        "content": "Describe rate limiting strategy, limits per endpoint/user, and behavior when limits are exceeded.",
                        "priority": "medium",
                        "status": "draft",
                    },
                    {
                        "title": "Performance Requirements",
                        "content": "Specify expected response times, throughput targets, and scalability requirements.",
                        "priority": "medium",
                        "status": "draft",
                    },
                    {
                        "title": "Testing Strategy",
                        "content": "Describe the testing approach: unit tests, integration tests, load tests, and test coverage requirements.",
                        "priority": "low",
                        "status": "draft",
                    },
                ],
            },
            "cli-tool": {
                "name": "cli-tool",
                "display_name": "CLI Application",
                "description": "Command-line interface application specification template",
                "description_cn": "命令行应用规范模板",
                "suggested_tech_stack": [
                    "Python", "argparse", "click (optional)",
                    "rich (optional)", "pytest",
                ],
                "default_constraints": [
                    "Follow POSIX CLI conventions (single-dash short opts, double-dash long opts)",
                    "All commands must have --help documentation",
                    "Support --version flag",
                    "Zero external dependencies unless absolutely necessary",
                    "Graceful error handling with user-friendly messages",
                    "Support piping and redirection where applicable",
                ],
                "default_acceptance_criteria": [
                    "All commands work as documented in --help",
                    "Error messages are clear and actionable",
                    "Exit codes follow Unix conventions (0=success, non-zero=error)",
                    "Works on Linux, macOS, and Windows",
                    "No external dependencies required for core functionality",
                ],
                "sections": [
                    {
                        "title": "Overview",
                        "content": "Describe the purpose of the CLI tool. What tasks does it automate? Who are the target users?",
                        "priority": "high",
                        "status": "draft",
                    },
                    {
                        "title": "Commands & Arguments",
                        "content": "List all commands, subcommands, flags, and arguments with their descriptions.\n\nExample:\n- specforge init [path] - Initialize a new project\n- specforge new --template NAME - Create a new spec\n- specforge validate FILE - Validate a spec file",
                        "priority": "high",
                        "status": "draft",
                    },
                    {
                        "title": "Input & Output",
                        "content": "Describe input formats, output formats, and how the tool handles stdin/stdout/stderr.",
                        "priority": "high",
                        "status": "draft",
                    },
                    {
                        "title": "Configuration",
                        "content": "Describe configuration file format, environment variables, and precedence rules.",
                        "priority": "medium",
                        "status": "draft",
                    },
                    {
                        "title": "Error Handling",
                        "content": "Define error scenarios, exit codes, and user-facing error messages.",
                        "priority": "medium",
                        "status": "draft",
                    },
                    {
                        "title": "Testing Strategy",
                        "content": "Describe the testing approach for CLI commands.",
                        "priority": "low",
                        "status": "draft",
                    },
                ],
            },
            "library": {
                "name": "library",
                "display_name": "Library / SDK",
                "description": "Library or SDK specification template",
                "description_cn": "库/SDK 规范模板",
                "suggested_tech_stack": [
                    "Python", "setuptools", "pytest",
                    "sphinx (docs)", "mypy",
                ],
                "default_constraints": [
                    "Follow semantic versioning (SemVer)",
                    "Public API must have type hints",
                    "All public functions must have docstrings",
                    "Backward compatibility must be maintained within major versions",
                    "No breaking changes without major version bump",
                    "Minimum Python version must be specified",
                ],
                "default_acceptance_criteria": [
                    "All public APIs have complete type hints",
                    "Documentation coverage >= 90%",
                    "Test coverage >= 80%",
                    "No known critical or high-severity bugs",
                    "API is stable and follows consistent naming conventions",
                    "Works on supported Python versions without errors",
                ],
                "sections": [
                    {
                        "title": "Overview",
                        "content": "Describe the library's purpose, target audience, and key features.",
                        "priority": "high",
                        "status": "draft",
                    },
                    {
                        "title": "Public API",
                        "content": "List all public classes, functions, and constants with their signatures and descriptions.",
                        "priority": "high",
                        "status": "draft",
                    },
                    {
                        "title": "Installation & Setup",
                        "content": "Describe installation methods, configuration options, and initial setup steps.",
                        "priority": "high",
                        "status": "draft",
                    },
                    {
                        "title": "Usage Examples",
                        "content": "Provide code examples for common use cases.",
                        "priority": "high",
                        "status": "draft",
                    },
                    {
                        "title": "Dependencies",
                        "content": "List all dependencies (required and optional) with version constraints.",
                        "priority": "medium",
                        "status": "draft",
                    },
                    {
                        "title": "Error Handling",
                        "content": "Define custom exceptions and error handling patterns.",
                        "priority": "medium",
                        "status": "draft",
                    },
                    {
                        "title": "Versioning & Compatibility",
                        "content": "Describe versioning strategy and backward compatibility guarantees.",
                        "priority": "medium",
                        "status": "draft",
                    },
                    {
                        "title": "Testing",
                        "content": "Describe testing requirements and how to run tests.",
                        "priority": "low",
                        "status": "draft",
                    },
                ],
            },
            "microservice": {
                "name": "microservice",
                "display_name": "Microservice",
                "description": "Microservice architecture specification template",
                "description_cn": "微服务架构规范模板",
                "suggested_tech_stack": [
                    "Python", "FastAPI", "gRPC", "PostgreSQL",
                    "Redis", "RabbitMQ/Kafka", "Docker", "Kubernetes",
                ],
                "default_constraints": [
                    "Service must be independently deployable",
                    "Define clear service boundaries and API contracts",
                    "Use asynchronous communication for inter-service calls where possible",
                    "Implement circuit breaker pattern for external dependencies",
                    "All configuration must be externalized (environment variables / config service)",
                    "Health check endpoints: /health and /ready",
                    "Structured logging with correlation IDs",
                ],
                "default_acceptance_criteria": [
                    "Service starts and stops gracefully",
                    "Health check endpoints return correct status",
                    "Service can handle expected load without degradation",
                    "Database migrations run successfully",
                    "Integration with dependent services works correctly",
                    "Monitoring and alerting are configured",
                ],
                "sections": [
                    {
                        "title": "Service Overview",
                        "content": "Describe the microservice's purpose, responsibilities, and its role in the larger system.",
                        "priority": "high",
                        "status": "draft",
                    },
                    {
                        "title": "API Contract",
                        "content": "Define the service's API (REST/gRPC) with request/response schemas.",
                        "priority": "high",
                        "status": "draft",
                    },
                    {
                        "title": "Data Model",
                        "content": "Describe the data model, database schema, and data ownership.",
                        "priority": "high",
                        "status": "draft",
                    },
                    {
                        "title": "Integration Points",
                        "content": "List all external services and systems this service interacts with.",
                        "priority": "high",
                        "status": "draft",
                    },
                    {
                        "title": "Event Handling",
                        "content": "Describe events this service publishes and subscribes to.",
                        "priority": "medium",
                        "status": "draft",
                    },
                    {
                        "title": "Error Handling & Resilience",
                        "content": "Describe error handling, retry strategies, and circuit breaker patterns.",
                        "priority": "medium",
                        "status": "draft",
                    },
                    {
                        "title": "Deployment",
                        "content": "Describe deployment strategy, containerization, and infrastructure requirements.",
                        "priority": "medium",
                        "status": "draft",
                    },
                    {
                        "title": "Monitoring & Observability",
                        "content": "Describe logging, metrics, tracing, and alerting requirements.",
                        "priority": "medium",
                        "status": "draft",
                    },
                ],
            },
            "fullstack": {
                "name": "fullstack",
                "display_name": "Full-Stack Application",
                "description": "Full-stack web application specification template",
                "description_cn": "全栈 Web 应用规范模板",
                "suggested_tech_stack": [
                    "React/Next.js", "TypeScript", "Node.js/Python",
                    "PostgreSQL", "Redis", "Docker", "Tailwind CSS",
                ],
                "default_constraints": [
                    "Mobile-first responsive design",
                    "Server-side rendering for SEO-critical pages",
                    "All user inputs must be validated on both client and server",
                    "Use HTTPS everywhere",
                    "Implement proper CSRF protection",
                    "Follow accessibility guidelines (WCAG 2.1 AA)",
                    "State management must be predictable and debuggable",
                ],
                "default_acceptance_criteria": [
                    "All pages load within 3 seconds on 3G connections",
                    "Application works on Chrome, Firefox, Safari, and Edge (latest 2 versions)",
                    "Mobile and desktop layouts are fully functional",
                    "All forms validate input and show clear error messages",
                    "User authentication (login/logout/signup) works correctly",
                    "Core user flows are end-to-end tested",
                ],
                "sections": [
                    {
                        "title": "Product Overview",
                        "content": "Describe the product vision, target users, and core value proposition.",
                        "priority": "high",
                        "status": "draft",
                    },
                    {
                        "title": "User Flows",
                        "content": "Describe the main user journeys and interactions with wireframe descriptions.",
                        "priority": "high",
                        "status": "draft",
                    },
                    {
                        "title": "Frontend Architecture",
                        "content": "Describe the frontend tech stack, component structure, routing, and state management.",
                        "priority": "high",
                        "status": "draft",
                    },
                    {
                        "title": "Backend Architecture",
                        "content": "Describe the backend tech stack, API design, and service layer.",
                        "priority": "high",
                        "status": "draft",
                    },
                    {
                        "title": "Data Model",
                        "content": "Define the database schema, entity relationships, and data flow.",
                        "priority": "high",
                        "status": "draft",
                    },
                    {
                        "title": "Authentication & Authorization",
                        "content": "Describe user authentication, session management, and role-based access control.",
                        "priority": "high",
                        "status": "draft",
                    },
                    {
                        "title": "UI/UX Design",
                        "content": "Describe the design system, color palette, typography, and component library.",
                        "priority": "medium",
                        "status": "draft",
                    },
                    {
                        "title": "Performance & Optimization",
                        "content": "Define performance targets, caching strategy, and optimization approaches.",
                        "priority": "medium",
                        "status": "draft",
                    },
                    {
                        "title": "Security",
                        "content": "Describe security measures: XSS prevention, CSRF protection, data encryption, etc.",
                        "priority": "medium",
                        "status": "draft",
                    },
                    {
                        "title": "Testing Strategy",
                        "content": "Describe testing approach for frontend, backend, and integration.",
                        "priority": "low",
                        "status": "draft",
                    },
                    {
                        "title": "Deployment & DevOps",
                        "content": "Describe CI/CD pipeline, staging/production environments, and monitoring.",
                        "priority": "low",
                        "status": "draft",
                    },
                ],
            },
        }

    def list_templates(self) -> List[Dict[str, Any]]:
        """Return a list of all available templates with summary info."""
        result = []
        for key, tmpl in self._templates.items():
            result.append({
                "name": tmpl["name"],
                "display_name": tmpl["display_name"],
                "description": tmpl["description"],
                "section_count": len(tmpl["sections"]),
                "tech_stack": tmpl["suggested_tech_stack"],
            })
        return result

    def get_template(self, name: str) -> Optional[Dict[str, Any]]:
        """Get a template by name. Returns None if not found."""
        return self._templates.get(name)

    def has_template(self, name: str) -> bool:
        """Check if a template exists."""
        return name in self._templates

    def apply_template(self, name: str, project_name: str = "", author: str = "") -> SpecDocument:
        """
        Create a SpecDocument from a template.

        Args:
            name: Template name (e.g., 'web-api').
            project_name: Override the spec name.
            author: Author name.

        Returns:
            A populated SpecDocument instance.

        Raises:
            ValueError: If the template name is not found.
        """
        tmpl = self.get_template(name)
        if tmpl is None:
            available = ", ".join(self._templates.keys())
            raise ValueError(
                f"Template '{name}' not found. Available: {available}"
            )

        sections = [
            SpecSection(
                title=s["title"],
                content=s["content"],
                priority=s.get("priority", "medium"),
                status=s.get("status", "draft"),
            )
            for s in tmpl["sections"]
        ]

        doc = SpecDocument(
            name=project_name or tmpl["display_name"],
            version="1.0.0",
            description=tmpl["description"],
            author=author,
            sections=sections,
            tech_stack=list(tmpl["suggested_tech_stack"]),
            constraints=list(tmpl["default_constraints"]),
            acceptance_criteria=list(tmpl["default_acceptance_criteria"]),
        )
        return doc
