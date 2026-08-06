---
inclusion: fileMatch
fileMatchPattern: "**/*.java"
---

# Java / Spring Boot Standards

Standards that apply when writing java code for UK Government digital services.

## Java / Spring Boot

- Use constructor injection, not field injection (JV-001)
- No System.out.println in production code (JV-002)
- Use parameterised queries with JPA/JDBC (JV-003)
- REST controllers must validate input with @Valid (JV-004)
- Use SLF4J for logging, not java.util.logging or Log4j directly (JV-006)
- Use records for DTOs (Java 17+) (JV-007)
- Structured logging in JSON format (JV-008)
