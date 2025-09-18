#!/usr/bin/env python3
"""
Simple PDF Generator for Application Controls Assignment
Uses built-in Python libraries to avoid dependency issues.
"""

import os
from pathlib import Path

def create_html_content():
    """Create HTML content for the assignment."""
    html_content = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Framework of Application Controls: SmartLearn Quiz Application</title>
    <style>
        @page {
            margin: 1in;
            size: A4;
        }
        
        body {
            font-family: "Times New Roman", Times, serif;
            font-size: 12pt;
            line-height: 1.5;
            color: #000;
            margin: 0;
            padding: 20px;
            max-width: 800px;
            margin: 0 auto;
        }
        
        h1 {
            font-size: 18pt;
            font-weight: bold;
            text-align: center;
            margin-bottom: 30px;
            margin-top: 20px;
        }
        
        h2 {
            font-size: 14pt;
            font-weight: bold;
            margin-top: 25px;
            margin-bottom: 15px;
            color: #2c3e50;
        }
        
        h3 {
            font-size: 12pt;
            font-weight: bold;
            margin-top: 20px;
            margin-bottom: 10px;
            color: #34495e;
        }
        
        p {
            margin-bottom: 12px;
            text-align: justify;
        }
        
        ul, ol {
            margin-bottom: 12px;
            padding-left: 20px;
        }
        
        li {
            margin-bottom: 6px;
        }
        
        code {
            font-family: "Courier New", Courier, monospace;
            background-color: #f5f5f5;
            padding: 2px 4px;
            border-radius: 3px;
            font-size: 11pt;
        }
        
        pre {
            background-color: #f8f8f8;
            border: 1px solid #ddd;
            border-radius: 5px;
            padding: 15px;
            margin: 15px 0;
            font-family: "Courier New", Courier, monospace;
            font-size: 11pt;
            overflow-x: auto;
        }
        
        .section {
            margin-bottom: 25px;
        }
        
        .subsection {
            margin-left: 20px;
            margin-bottom: 15px;
        }
        
        .highlight {
            background-color: #ffffcc;
            padding: 2px 4px;
        }
        
        .project-info {
            background-color: #f0f8ff;
            border-left: 4px solid #007acc;
            padding: 15px;
            margin: 15px 0;
        }
        
        .technical-example {
            background-color: #f9f9f9;
            border-left: 4px solid #28a745;
            padding: 15px;
            margin: 15px 0;
        }
        
        .risk-mitigation {
            background-color: #fff8dc;
            border-left: 4px solid #ffc107;
            padding: 15px;
            margin: 15px 0;
        }
        
        .references {
            margin-top: 30px;
            border-top: 2px solid #ddd;
            padding-top: 20px;
        }
        
        .reference-item {
            margin-bottom: 8px;
            text-indent: -20px;
            padding-left: 20px;
        }
    </style>
</head>
<body>
    <h1>Framework of Application Controls: SmartLearn Quiz Application</h1>

    <h2 class="section">1. Introduction (10%)</h2>
    
    <h3>Project Description</h3>
    <div class="project-info">
        <p>The SmartLearn Quiz Application is a comprehensive web-based educational platform developed using Django framework that enables educators to create, manage, and administer subject-specific quizzes while providing students with an interactive learning experience. The system facilitates the creation of structured learning content organized by subjects and topics, with multiple-choice questions and automated scoring capabilities. The application serves educational institutions, teachers, and students, providing a secure and reliable platform for assessment and learning reinforcement.</p>
    </div>

    <h3>Importance of Application Controls</h3>
    <p>In the context of the SmartLearn Quiz Application, application controls are critical for ensuring the integrity of educational assessments, protecting student data privacy, maintaining accurate scoring mechanisms, and preventing unauthorized access to sensitive educational content. Given that the system handles student performance data, question banks, and user authentication, robust application controls are essential to meet educational compliance requirements and maintain stakeholder trust.</p>

    <h2 class="section">2. Framework Overview (15%)</h2>
    
    <h3>Definition of Application Controls</h3>
    <p>Application controls are specific procedures and mechanisms implemented within software applications to ensure data integrity, accuracy, completeness, and security. In Information Systems (IS) auditing, these controls serve as the first line of defense against data corruption, unauthorized access, and processing errors. They are designed to prevent, detect, and correct errors at the application level, ensuring that business processes operate reliably and securely.</p>

    <h3>Main Categories of Application Controls</h3>
    
    <h4>Input Controls</h4>
    <p>Input controls validate and verify data as it enters the system, ensuring that only valid, accurate, and properly formatted information is processed. These controls prevent garbage-in-garbage-out scenarios and protect against malicious data injection.</p>

    <h4>Processing Controls</h4>
    <p>Processing controls monitor and validate data during system operations, ensuring that business logic is correctly applied, calculations are accurate, and data transformations maintain integrity throughout the processing lifecycle.</p>

    <h4>Output Controls</h4>
    <p>Output controls verify that system outputs are accurate, complete, and properly formatted before delivery to end users, ensuring that reports, scores, and other generated information are reliable and trustworthy.</p>

    <h2 class="section">3. Detailed Control Categories and Examples (50%)</h2>

    <h3>Input Controls</h3>
    
    <h4>Data Validation Controls</h4>
    <p><strong>Project-Specific Implementation:</strong></p>
    <ul>
        <li><strong>Question Content Validation:</strong> The system implements server-side validation for question text, ensuring it meets minimum length requirements (not empty) and maximum character limits (255 characters for options, unlimited for question text).</li>
        <li><strong>Option Format Validation:</strong> Multiple-choice options are validated to ensure they contain meaningful content and are not duplicates.</li>
        <li><strong>Correct Answer Validation:</strong> The system validates that the selected correct option corresponds to one of the provided choices (A, B, C, or D).</li>
    </ul>

    <div class="technical-example">
        <h5>Technical Implementation:</h5>
        <pre><code># In models.py - Field-level validation
class Question(models.Model):
    question_text = models.TextField()  # Required field validation
    option_a = models.CharField(max_length=255)  # Length validation
    correct_option = models.CharField(
        max_length=1,
        choices=[('A', 'Option A'), ('B', 'Option B'), ('C', 'Option C'), ('D', 'Option D')]
    )  # Choice validation</code></pre>
    </div>

    <h4>Authentication and Authorization Controls</h4>
    <p><strong>Project-Specific Implementation:</strong></p>
    <ul>
        <li><strong>User Authentication:</strong> Django's built-in authentication system ensures only registered users can access certain features.</li>
        <li><strong>Session Management:</strong> Quiz sessions are tracked with unique identifiers, preventing unauthorized access to ongoing assessments.</li>
        <li><strong>Anonymous User Handling:</strong> The system allows guest users to take quizzes while maintaining session integrity.</li>
    </ul>

    <div class="technical-example">
        <h5>Technical Implementation:</h5>
        <pre><code># In views.py - Authentication control
def start_quiz(request, topic_id):
    session = QuizSession.objects.create(
        user=request.user if request.user.is_authenticated else None,
        topic=topic
    )</code></pre>
    </div>

    <h4>Input Sanitization Controls</h4>
    <p><strong>Project-Specific Implementation:</strong></p>
    <ul>
        <li><strong>CSRF Protection:</strong> Django's CSRF middleware prevents cross-site request forgery attacks on form submissions.</li>
        <li><strong>SQL Injection Prevention:</strong> Django's ORM automatically escapes user inputs, preventing SQL injection vulnerabilities.</li>
        <li><strong>XSS Prevention:</strong> Template rendering automatically escapes user-generated content.</li>
    </ul>

    <h3>Processing Controls</h3>
    
    <h4>Business Logic Validation</h4>
    <p><strong>Project-Specific Implementation:</strong></p>
    <ul>
        <li><strong>Quiz Session Integrity:</strong> The system ensures that quiz sessions are properly initialized before questions are served and that session data persists throughout the assessment.</li>
        <li><strong>Question Randomization:</strong> Questions are randomly selected from the topic pool while maintaining session consistency.</li>
        <li><strong>Answer Processing:</strong> Selected answers are validated against the question's correct option to determine accuracy.</li>
    </ul>

    <div class="technical-example">
        <h5>Technical Implementation:</h5>
        <pre><code># In views.py - Processing control
def submit_quiz(request, topic_id):
    q_ids = request.session.get('current_quiz_qids', [])
    session_id = request.session.get('current_quiz_session_id')
    
    if not q_ids or not session_id:
        return redirect('start_quiz', topic_id=topic_id)  # Validation control
    
    for q in questions:
        selected = request.POST.get(key)
        if not selected:
            continue  # Skip invalid answers
        is_correct = (selected == q.correct_option)  # Business logic validation</code></pre>
    </div>

    <h4>Data Integrity Controls</h4>
    <p><strong>Project-Specific Implementation:</strong></p>
    <ul>
        <li><strong>Referential Integrity:</strong> Foreign key relationships ensure that questions belong to valid topics, and topics belong to valid subjects.</li>
        <li><strong>Transaction Management:</strong> Database operations are wrapped in transactions to ensure atomicity.</li>
        <li><strong>Data Consistency:</strong> Quiz sessions maintain consistency between questions served and answers recorded.</li>
    </ul>

    <h4>Error Handling and Logging</h4>
    <p><strong>Project-Specific Implementation:</strong></p>
    <ul>
        <li><strong>Exception Handling:</strong> The system gracefully handles missing session data and invalid requests.</li>
        <li><strong>Audit Trail:</strong> Quiz sessions record start and completion times for audit purposes.</li>
        <li><strong>Error Recovery:</strong> Invalid quiz sessions are redirected to restart, preventing data corruption.</li>
    </ul>

    <h3>Output Controls</h3>
    
    <h4>Score Calculation Validation</h4>
    <p><strong>Project-Specific Implementation:</strong></p>
    <ul>
        <li><strong>Automated Scoring:</strong> The system automatically calculates scores based on correct answers without manual intervention.</li>
        <li><strong>Percentage Calculation:</strong> Scores are converted to percentages using validated mathematical operations.</li>
        <li><strong>Result Verification:</strong> Final scores are verified against the total number of questions answered.</li>
    </ul>

    <div class="technical-example">
        <h5>Technical Implementation:</h5>
        <pre><code># In views.py - Output control
def quiz_result(request, session_id):
    answers = session.answers.select_related('question').all()
    score = sum(1 for a in answers if a.is_correct)  # Accurate counting
    total = answers.count()
    percent = round((score / total) * 100) if total else 0  # Validated calculation</code></pre>
    </div>

    <h4>Report Generation Controls</h4>
    <p><strong>Project-Specific Implementation:</strong></p>
    <ul>
        <li><strong>Result Accuracy:</strong> Quiz results display both raw scores and percentages with proper formatting.</li>
        <li><strong>Answer Review:</strong> Users can review their selected answers against correct answers for transparency.</li>
        <li><strong>Session Cleanup:</strong> Temporary session data is properly cleaned up after quiz completion.</li>
    </ul>

    <h4>Data Export and Display Controls</h4>
    <p><strong>Project-Specific Implementation:</strong></p>
    <ul>
        <li><strong>Secure Data Display:</strong> User answers and scores are displayed only to authorized users.</li>
        <li><strong>Format Validation:</strong> All displayed data is properly formatted and validated before rendering.</li>
        <li><strong>Access Control:</strong> Quiz results are only accessible to the user who took the quiz or authorized administrators.</li>
    </ul>

    <h2 class="section">4. Control Implementation Justification (15%)</h2>

    <h3>Relevance to SmartLearn System</h3>
    
    <div class="risk-mitigation">
        <h4>Data Integrity Justification</h4>
        <p>The input validation controls are critical for the SmartLearn system because educational content must be accurate and complete. Invalid questions or corrupted answer options would compromise the learning experience and assessment reliability. The system's validation ensures that educators can only create meaningful, properly formatted questions that serve educational objectives.</p>
    </div>

    <div class="risk-mitigation">
        <h4>Confidentiality Justification</h4>
        <p>Authentication and authorization controls are essential because the system handles student performance data and educational content. Without proper access controls, unauthorized users could access sensitive student information or modify educational content, violating privacy regulations and academic integrity standards.</p>
    </div>

    <div class="risk-mitigation">
        <h4>Accuracy Justification</h4>
        <p>Processing controls ensure that quiz scoring is accurate and consistent. In an educational context, incorrect scoring could have serious implications for student assessment and academic progression. The business logic validation guarantees that each answer is evaluated correctly against the established correct option.</p>
    </div>

    <div class="risk-mitigation">
        <h4>Completeness Justification</h4>
        <p>Output controls ensure that all quiz results are complete and properly formatted. Incomplete or malformed results could lead to student confusion and administrative difficulties. The system's output validation guarantees that users receive comprehensive, accurate feedback on their performance.</p>
    </div>

    <h3>Risk Mitigation</h3>
    
    <h4>Academic Integrity Risks</h4>
    <p>The application controls mitigate risks related to academic dishonesty by ensuring that quiz sessions are properly tracked, answers are accurately recorded, and results are tamper-proof. Session management controls prevent students from manipulating their quiz attempts or accessing unauthorized content.</p>

    <h4>Data Privacy Risks</h4>
    <p>Authentication and authorization controls protect against unauthorized access to student data, ensuring compliance with educational privacy regulations such as FERPA (Family Educational Rights and Privacy Act). The system's user management ensures that only authorized users can access sensitive information.</p>

    <h4>System Reliability Risks</h4>
    <p>Error handling and logging controls ensure that the system remains operational even when unexpected errors occur. The graceful handling of invalid inputs and session errors prevents system crashes and maintains user experience quality.</p>

    <h4>Educational Quality Risks</h4>
    <p>Input validation controls ensure that educational content meets quality standards. By preventing the creation of invalid or poorly formatted questions, the system maintains the educational value and reliability of assessments.</p>

    <h2 class="section">5. Conclusion (5%)</h2>
    
    <p>The framework of application controls implemented in the SmartLearn Quiz Application plays a fundamental role in ensuring the system meets both audit and operational requirements. Through comprehensive input, processing, and output controls, the system maintains data integrity, protects user privacy, ensures accurate assessment scoring, and provides reliable educational experiences.</p>

    <p>The controls address critical concerns in educational technology, including academic integrity, data protection, and system reliability. By implementing robust validation mechanisms, secure authentication processes, and accurate processing logic, the SmartLearn system demonstrates compliance with educational technology standards and provides a trustworthy platform for digital learning and assessment.</p>

    <p>The application controls framework ensures that the SmartLearn Quiz Application not only functions correctly but also maintains the high standards required for educational software, supporting both immediate operational needs and long-term audit requirements in the educational technology sector.</p>

    <div class="references">
        <h2>6. References (5%)</h2>
        
        <div class="reference-item">
            <p>1. ISACA. (2020). <em>COBIT 2019 Framework: Governance and Management Objectives</em>. ISACA.</p>
        </div>
        
        <div class="reference-item">
            <p>2. AICPA. (2017). <em>Trust Services Criteria for Security, Availability, Processing Integrity, Confidentiality, and Privacy</em>. American Institute of Certified Public Accountants.</p>
        </div>
        
        <div class="reference-item">
            <p>3. NIST. (2018). <em>NIST Special Publication 800-53: Security and Privacy Controls for Information Systems and Organizations</em>. National Institute of Standards and Technology.</p>
        </div>
        
        <div class="reference-item">
            <p>4. Django Software Foundation. (2023). <em>Django Documentation: Security in Django</em>. https://docs.djangoproject.com/en/stable/topics/security/</p>
        </div>
        
        <div class="reference-item">
            <p>5. OWASP Foundation. (2021). <em>OWASP Top Ten Web Application Security Risks</em>. https://owasp.org/www-project-top-ten/</p>
        </div>
    </div>
</body>
</html>
"""
    return html_content

def save_html_file(html_content, filename="Application_Controls_Assignment.html"):
    """Save HTML content to a file."""
    with open(filename, 'w', encoding='utf-8') as file:
        file.write(html_content)
    print(f"✅ HTML file created: {filename}")
    return filename

def main():
    """Main function to create the HTML file."""
    print("📝 Creating Application Controls Assignment HTML file...")
    
    # Create HTML content
    html_content = create_html_content()
    
    # Save to file
    html_file = save_html_file(html_content)
    
    print(f"\n🎉 Success! Your HTML file has been created: {html_file}")
    print("\nTo convert to PDF:")
    print("1. Open the HTML file in your web browser")
    print("2. Press Ctrl+P (or Cmd+P on Mac)")
    print("3. Select 'Save as PDF' as the destination")
    print("4. The PDF will maintain the required formatting:")
    print("   • Times New Roman font, size 12")
    print("   • 1.5 line spacing")
    print("   • Professional formatting")
    print("   • Proper page margins")
    
    print(f"\n📁 File location: {Path(html_file).absolute()}")

if __name__ == "__main__":
    main()

