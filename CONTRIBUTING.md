# Contributing to Grocery Store Management System

Thank you for your interest in contributing to the Grocery Store Management System! This document provides guidelines and information for contributors.

## 🤝 How to Contribute

### 1. Fork the Repository
- Click the "Fork" button on the GitHub repository page
- Clone your forked repository to your local machine

### 2. Set Up Development Environment
```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/grocery-store-management.git
cd grocery-store-management

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r backend/requirements.txt
pip install pytest pytest-cov flake8

# Run the application
python backend/app.py
```

### 3. Create a Feature Branch
```bash
git checkout -b feature/your-feature-name
# or
git checkout -b bugfix/issue-description
```

### 4. Make Your Changes
- Write clean, readable code
- Follow the existing code style
- Add comments for complex logic
- Update documentation if needed

### 5. Test Your Changes
```bash
# Run tests
cd backend
python -m pytest

# Run linting
flake8 .

# Test the application manually
python app.py
```

### 6. Commit Your Changes
```bash
git add .
git commit -m "Add: Brief description of your changes"
```

### 7. Push and Create Pull Request
```bash
git push origin feature/your-feature-name
```
Then create a Pull Request on GitHub.

## 📋 Code Style Guidelines

### Python
- Follow PEP 8 style guide
- Use meaningful variable and function names
- Add docstrings for functions and classes
- Maximum line length: 127 characters

### JavaScript
- Use camelCase for variables and functions
- Use meaningful names
- Add comments for complex logic
- Follow existing code patterns

### CSS
- Use meaningful class names
- Group related styles together
- Use CSS variables for consistency
- Follow BEM methodology when possible

## 🐛 Reporting Bugs

When reporting bugs, please include:
1. **Description**: Clear description of the bug
2. **Steps to Reproduce**: Detailed steps to reproduce the issue
3. **Expected Behavior**: What should happen
4. **Actual Behavior**: What actually happens
5. **Environment**: OS, Python version, browser version
6. **Screenshots**: If applicable

## ✨ Suggesting Features

When suggesting features:
1. **Use Issues**: Create a GitHub issue
2. **Be Specific**: Describe the feature in detail
3. **Explain Use Case**: Why would this be useful?
4. **Consider Implementation**: Any ideas on how to implement?

## 🏗️ Project Structure

```
grocery-store-management/
├── backend/
│   ├── app.py              # Main Flask application
│   ├── requirements.txt    # Python dependencies
│   ├── seed_data.py       # Sample data seeder
│   ├── templates/
│   │   └── index.html     # Main frontend template
│   └── static/
│       ├── css/
│       │   └── style.css  # Custom styles
│       └── js/
│           └── app.js     # Frontend JavaScript
├── .github/
│   └── workflows/
│       └── ci.yml         # GitHub Actions CI/CD
├── README.md              # Project documentation
├── CONTRIBUTING.md        # This file
├── LICENSE                # MIT License
└── .gitignore            # Git ignore rules
```

## 🧪 Testing

### Running Tests
```bash
cd backend
python -m pytest
```

### Test Coverage
```bash
cd backend
python -m pytest --cov=app --cov-report=html
```

### Manual Testing
1. Start the application: `python backend/app.py`
2. Open browser: `http://localhost:5000`
3. Test all features:
   - Add/Edit/Delete products
   - Manage categories
   - Update inventory
   - Create orders
   - View dashboard

## 📝 Pull Request Guidelines

### Before Submitting
- [ ] Code follows style guidelines
- [ ] Tests pass locally
- [ ] Documentation updated if needed
- [ ] No merge conflicts
- [ ] Descriptive commit messages

### PR Description Template
```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
- [ ] Tests pass locally
- [ ] Manual testing completed
- [ ] Screenshots attached (if UI changes)

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Documentation updated
```

## 🏷️ Issue Labels

- `bug`: Something isn't working
- `enhancement`: New feature or request
- `documentation`: Improvements to documentation
- `good first issue`: Good for newcomers
- `help wanted`: Extra attention is needed
- `question`: Further information is requested

## 📞 Getting Help

- **GitHub Issues**: For bugs and feature requests
- **Discussions**: For questions and general discussion
- **Email**: [Your email if you want to provide it]

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to the Grocery Store Management System! 🎉
