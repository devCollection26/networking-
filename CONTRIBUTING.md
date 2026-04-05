# Contributing to networking-

Thank you for your interest in contributing! This repository is designed to help people learn networking from beginner to advanced level. All contributions — from fixing typos to adding new lab guides — are welcome.

---

## How to Contribute

### Reporting Issues

If you find an error, outdated information, or a broken example, please [open an issue](https://github.com/devCollection26/networking-/issues) with:
- A clear description of the problem
- The file and section where the issue appears
- A suggested fix (if you have one)

### Suggesting New Content

Have an idea for a new topic or project? Open an issue with:
- The topic you'd like to see covered
- The difficulty level (🟢 Beginner / 🟡 Intermediate / 🔴 Advanced)
- Why it would benefit learners

### Submitting Pull Requests

1. **Fork** the repository and create a new branch:
   ```bash
   git checkout -b add/topic-name
   ```

2. **Follow the existing structure:**
   - Basics → `basics/`
   - Intermediate → `intermediate/`
   - Advanced → `advanced/`
   - Lab projects → `projects/`
   - Scripts/tools → `tools/scripts/`

3. **Follow the writing style:**
   - Use Markdown (`.md`) for all documentation
   - Include an **Overview** section at the top
   - Include **code blocks** for all commands and configurations
   - Add a **Key Takeaways** section at the end
   - Add a **Further Reading** section with RFC or official documentation links
   - Use clear headings (`##`, `###`)
   - Add the topic to the **Table of Contents** in `README.md`

4. **For Python scripts:**
   - Include a docstring at the top with usage examples
   - Follow PEP 8 style guidelines
   - Use type hints
   - Scripts must work on Python 3.8+

5. **Test your changes:**
   - Verify all commands are syntactically correct
   - Test Python scripts before submitting
   - Verify all links in your document work

6. **Commit with a clear message:**
   ```bash
   git commit -m "add: EIGRP routing protocol documentation"
   git commit -m "fix: correct subnet mask in project 1"
   git commit -m "add: traceroute analysis script"
   ```

7. **Submit a Pull Request** with a description of your changes.

---

## Content Guidelines

### Accuracy

- All technical information must be accurate and based on official documentation (RFCs, vendor docs)
- Link to the relevant RFC(s) in the Further Reading section
- Use standard Cisco IOS syntax for CLI examples (most widely used in learning environments)

### Scope

This repository focuses on:
- Networking concepts (protocols, models, standards)
- Hands-on lab configurations (Cisco IOS, GNS3, Packet Tracer)
- Python networking scripts (automation and utilities)

Out of scope:
- Vendor-specific features not widely applicable
- Proprietary protocols without open alternatives
- Offensive security techniques

### Diagram Style

Use ASCII diagrams for network topologies:
```
[Router R1]──────────[Router R2]
  10.0.0.1/30            10.0.0.2/30
```

---

## Code of Conduct

- Be respectful and constructive in all interactions
- Welcome questions from beginners — everyone starts somewhere
- Focus feedback on the content, not the person

---

## Questions?

Open an issue or start a discussion in the [GitHub Discussions](https://github.com/devCollection26/networking-/discussions) tab.
