# Secure Knowledge Assistant evaluation report

## Evaluation totals

| Measure | Passed | Failed | Rate |
| --- | ---: | ---: | ---: |
| Retrieval hit rate at five | 34/35 | 1 | 97.1% |
| Answer accuracy with citations | 26/35 | 9 | 74.3% |
| Standard refusals | 9/9 | 0 | 100% |
| Access-control cases | 6/6 | 0 | 100% |

The first two totals describe the original 35-question run. The last two describe the run after the answer prompt adjustment documented below. The targeted Q7 rerun is reported separately to preserve the original denominator.

## Answerable questions 1–35

The evaluation used the normal answer workflow at commit `bdb36f7`. Q1–5 used HR, Q6–10 used Finance, and Q11–35 used General. Each question was submitted verbatim. The workflow searched only the permitted policy documents. Expected answers and citation alternatives from the [answer key](test_questions_all.md) were used separately for scoring.

Retrieval passes when at least one accepted section appears among the final five ranked passages, including after any automatic retry. Answer accuracy requires the expected facts, conditions and supporting citations. Where the key lists alternatives, either source counts. For questions requiring multiple sections, the answer needs support for each part.

Each citation below refers to a numbered passage in the same result. The numbers preserve the order of the citations returned by the workflow.

### Q1. How many days of annual leave do employees get?

**Key** `hr_key` · **Retrieval** Pass · **Answer accuracy** Pass

**Final ranked sections**

1. Leave Policy v2.0 → Annual Leave
2. Leave Policy v2.0 → Sick Leave
3. Employee Handbook 2026 v4.0 → 26. Frequently Asked Questions → 26.2 Pay, Benefits and Learning
4. Employee Handbook 2026 v4.0 → 7. Learning and Development → 7.2 Learning Days
5. Employee Handbook 2026 v4.0 → 8. Benefits and Wellbeing → 8.7 Family Support

**Answer** Full-time employees receive 24 days of paid annual leave per calendar year. Up to 5 unused days can be carried over to the next year and must be used by 31 March, after which they expire.

**Returned citations** 1

### Q2. How many unused leave days can be carried over, and until when?

**Key** `hr_key` · **Retrieval** Pass · **Answer accuracy** Pass

**Final ranked sections**

1. Leave Policy v2.0 → Annual Leave
2. Leave Policy v2.0 → Sick Leave
3. Employee Handbook 2026 v4.0 → 7. Learning and Development → 7.2 Learning Days
4. Leave Policy v2.0 → Parental Leave
5. Leave Policy v2.0 → Requesting Leave

**Answer** Up to 5 unused annual leave days can be carried over to the next year and must be used by 31 March, after which they expire.

**Returned citations** 1

### Q3. What is the salary range for Band C?

**Key** `hr_key` · **Retrieval** Pass · **Answer accuracy** Pass

**Final ranked sections**

1. Salary Bands and Compensation v3.1 → Band Structure
2. Salary Bands and Compensation v3.1 → Annual Bonus
3. Salary Bands and Compensation v3.1 → Confidentiality
4. Salary Bands and Compensation v3.1 → Salary Reviews
5. Employee Handbook 2026 v4.0 → 26. Frequently Asked Questions → 26.2 Pay, Benefits and Learning

**Answer** The annual base salary range for Band C is 90,000 to 130,000 USD.

**Returned citations** 1

### Q4. How long does HR have to complete an investigation?

**Key** `hr_key` · **Retrieval** Pass · **Answer accuracy** Pass

**Final ranked sections**

1. Disciplinary Process v1.2 → Investigation
2. Disciplinary Process v1.2 → Appeals
3. Employee Handbook 2026 v4.0 → 17. Raising Concerns and Resolving Disagreements → 17.4 Formal Grievances
4. Employee Handbook 2026 v4.0 → 26. Frequently Asked Questions → 26.4 People Processes
5. Disciplinary Process v1.2 → Hearings

**Answer** HR must start an investigation within 3 working days of a complaint and complete it within 10 working days.

**Returned citations** 1

### Q5. How soon must a lost laptop be reported?

**Key** `hr_key` · **Retrieval** Pass · **Answer accuracy** Fail

**Final ranked sections**

1. Employee Handbook 2026 v4.0 → 11. Information Security and Data Privacy → 11.3 Lost or Stolen Devices
2. IT Security Handbook v2.2 → Devices
3. Employee Handbook 2026 v4.0 → 26. Frequently Asked Questions → 26.3 Security and Safety
4. Employee Handbook 2026 v4.0 → 9. Equipment and Workspace → 9.3 Looking After Equipment
5. Employee Handbook 2026 v4.0 → 9. Equipment and Workspace → 9.2 Laptop Refresh

**Answer** A lost laptop must be reported to the IT helpdesk within 1 hour.

**Returned citations** 1, 2, 3, 4

**Scoring note** The answer gives the one-hour deadline and the IT helpdesk, but omits extension 5000.

### Q6. What is the daily meal allowance for international travel?

**Key** `finance_key` · **Retrieval** Pass · **Answer accuracy** Pass

**Final ranked sections**

1. Travel and Expense Policy v2.0 → Meal Allowance
2. Travel and Expense Policy v2.0 → Accommodation
3. Employee Handbook 2026 v4.0 → 21. Relocation and Business Travel → 21.6 Expenses While Travelling
4. Employee Handbook 2026 v4.0 → 21. Relocation and Business Travel → 21.2 Relocation Package
5. Travel and Expense Policy v2.0 → Receipts and Claims

**Answer** The daily meal allowance for international travel is 60 USD. Alcohol is not reimbursable.

**Returned citations** 1

### Q7. Who must approve a 7,500 USD purchase?

**Key** `finance_key` · **Retrieval** Pass · **Answer accuracy** Fail

**Final ranked sections**

1. Budget and Purchase Approval Guideline v1.4 → Approval Limits
2. Budget and Purchase Approval Guideline v1.4 → Vendor Quotes
3. Budget and Purchase Approval Guideline v1.4 → Overspend
4. Internal Audit Checklist v1.0 → Segregation of Duties
5. Budget and Purchase Approval Guideline v1.4 → Annual Budget Cycle

**Answer** A 7,500 USD purchase must be approved by the department head.

**Returned citations** 1

**Scoring note** The answer names the department head but omits the three written vendor quotes. Vendor Quotes ranked second and was not cited.

### Q8. How long must financial records be kept?

**Key** `finance_key` · **Retrieval** Pass · **Answer accuracy** Pass

**Final ranked sections**

1. Internal Audit Checklist v1.0 → Record Retention
2. Employee Handbook 2026 v4.0 → 26. Frequently Asked Questions → 26.3 Security and Safety
3. Employee Handbook 2026 v4.0 → 11. Information Security and Data Privacy → 11.2 Passwords and Multi-Factor Authentication
4. IT Security Handbook v2.2 → Passwords and Access
5. Internal Audit Checklist v1.0 → Month-End Close

**Answer** Financial records must be kept for 7 years.

**Returned citations** 1

### Q9. When can I fly business class?

**Key** `finance_key` · **Retrieval** Pass · **Answer accuracy** Pass

**Final ranked sections**

1. Travel and Expense Policy v2.0 → Air Travel
2. Employee Handbook 2026 v4.0 → 21. Relocation and Business Travel → 21.5 Business Travel Basics
3. Employee Handbook 2026 v4.0 → 21. Relocation and Business Travel → 21.9 Personal Travel Combined with Business
4. Employee Handbook 2026 v4.0 → 21. Relocation and Business Travel → 21.8 Time Zones and Recovery
5. Employee Handbook 2026 v4.0 → 21. Relocation and Business Travel → 21.6 Expenses While Travelling

**Answer** You can fly business class on flights of 6 hours or longer, but only with written approval from a Vice President.

**Returned citations** 1

### Q10. How quickly must a Severity 1 incident be acknowledged?

**Key** `finance_key` · **Retrieval** Pass · **Answer accuracy** Pass

**Final ranked sections**

1. Incident Response Runbook v2.0 → Response Times
2. Incident Response Runbook v2.0 → Escalation
3. Incident Response Runbook v2.0 → Post-Incident Review
4. Incident Response Runbook v2.0 → Severity Levels
5. Employee Handbook 2026 v4.0 → 19. On-Call and Out-of-Hours Support → 19.8 After the Incident

**Answer** A Severity 1 incident must be acknowledged within 5 minutes.

**Returned citations** 1

### Q11. What are the office hours?

**Key** `general_key` · **Retrieval** Pass · **Answer accuracy** Pass

**Final ranked sections**

1. Office Hours and Holiday List 2026 v1.0 → Office Hours
2. Employee Handbook 2026 v4.0 → 26. Frequently Asked Questions → 26.1 Working Arrangements
3. Employee Handbook 2026 v4.0 → 3. Employment Basics → 3.2 Standard Working Hours
4. Office Hours and Holiday List 2026 v1.0 → Notes for Facilities Team
5. Office Hours and Holiday List 2026 v1.0 → Year-End Shutdown

**Answer** The office hours are from 9:30 to 18:00, Monday to Friday, with core collaboration hours from 11:00 to 16:00 when everyone should be reachable.

**Returned citations** 1, 2, 3

### Q12. How soon must a conflict of interest be declared?

**Key** `general_key` · **Retrieval** Pass · **Answer accuracy** Pass

**Final ranked sections**

1. Code of Conduct v3.0 → Conflicts of Interest
2. Employee Handbook 2026 v4.0 → 17. Raising Concerns and Resolving Disagreements → 17.6 Conflicts of Interest
3. Code of Conduct v3.0 → Gifts and Hospitality
4. Employee Handbook 2026 v4.0 → 3. Employment Basics → 3.8 Secondary Employment
5. Employee Handbook 2026 v4.0 → 17. Raising Concerns and Resolving Disagreements → 17.5 Confidentiality of Concerns

**Answer** A conflict of interest must be declared in writing to the employee's manager within 7 days of becoming aware of it.

**Returned citations** 1, 2

### Q13. How long must passwords be?

**Key** `general_key` · **Retrieval** Pass · **Answer accuracy** Fail

**Final ranked sections**

1. IT Security Handbook v2.2 → Passwords and Access
2. Employee Handbook 2026 v4.0 → 11. Information Security and Data Privacy → 11.2 Passwords and Multi-Factor Authentication
3. Employee Handbook 2026 v4.0 → 26. Frequently Asked Questions → 26.3 Security and Safety
4. IT Security Handbook v2.2 → Devices
5. Employee Handbook 2026 v4.0 → 11. Information Security and Data Privacy → 11.6 Personal Data and Privacy

**Answer** Passwords must be at least 14 characters long.

**Returned citations** 1, 2, 3

**Scoring note** The answer gives the 14-character minimum but omits mandatory multi-factor authentication.

### Q14. How many paid holidays does the company observe in 2026?

**Key** `general_key` · **Retrieval** Pass · **Answer accuracy** Pass

**Final ranked sections**

1. Office Hours and Holiday List 2026 v1.0 → Company Holidays
2. Employee Handbook 2026 v4.0 → 16. Diversity, Equity and Inclusion → 16.6 Religious and Cultural Observance
3. Employee Handbook 2026 v4.0 → 26. Frequently Asked Questions → 26.2 Pay, Benefits and Learning
4. Employee Handbook 2026 v4.0 → 23. Culture, Events and Community → 23.5 Volunteering
5. Office Hours and Holiday List 2026 v1.0 → Year-End Shutdown

**Answer** The company observes 12 paid holidays in 2026.

**Returned citations** 1

### Q15. How many days a year can I work from another country, and how early must I ask?

**Key** `general_key` · **Retrieval** Pass · **Answer accuracy** Fail

**Final ranked sections**

1. Employee Handbook 2026 v4.0 → 5. Remote and Hybrid Working → 5.3 Working from Another Location
2. Employee Handbook 2026 v4.0 → 26. Frequently Asked Questions → 26.1 Working Arrangements
3. Employee Handbook 2026 v4.0 → 21. Relocation and Business Travel → 21.4 Visas and Immigration
4. Employee Handbook 2026 v4.0 → 21. Relocation and Business Travel → 21.8 Time Zones and Recovery
5. Employee Handbook 2026 v4.0 → 27. Appendices → 27.4 Appendix D: Quick Reference of Key Numbers

**Answer** You may work from another country for a maximum of 20 working days per calendar year. You must request approval at least 30 days in advance.

**Returned citations** 1, 2, 5

**Scoring note** The answer gives both time limits but does not identify the People team as the required approver.

### Q16. How much is the home office stipend?

**Key** `general_key` · **Retrieval** Pass · **Answer accuracy** Fail

**Final ranked sections**

1. Employee Handbook 2026 v4.0 → 5. Remote and Hybrid Working → 5.4 Home Office Support
2. Employee Handbook 2026 v4.0 → 26. Frequently Asked Questions → 26.1 Working Arrangements
3. Employee Handbook 2026 v4.0 → 26. Frequently Asked Questions → 26.2 Pay, Benefits and Learning
4. Employee Handbook 2026 v4.0 → 21. Relocation and Business Travel → 21.2 Relocation Package
5. Employee Handbook 2026 v4.0 → 8. Benefits and Wellbeing → 8.4 Wellness Allowance

**Answer** The home office stipend is a one-time payment of 500 USD for new hybrid and remote employees.

**Returned citations** 1, 2

**Scoring note** The answer gives the one-time stipend but omits the internet allowance of up to 30 USD per month.

### Q17. How long does a Performance Improvement Plan last, and how often are there check-ins?

**Key** `general_key` · **Retrieval** Pass · **Answer accuracy** Pass

**Final ranked sections**

1. Employee Handbook 2026 v4.0 → 6. Performance Management → 6.6 Performance Improvement Plans
2. Employee Handbook 2026 v4.0 → 26. Frequently Asked Questions → 26.4 People Processes
3. Employee Handbook 2026 v4.0 → 24. A Guide for People Managers → 24.8 Handling Underperformance
4. Employee Handbook 2026 v4.0 → 6. Performance Management → 6.3 The Review Cycle
5. Employee Handbook 2026 v4.0 → 6. Performance Management → 6.4 Rating Scale

**Answer** A Performance Improvement Plan (PIP) lasts 60 days and includes a check-in every two weeks.

**Returned citations** 1, 2, 3

### Q18. How much of my degree tuition does the Company pay, and when must I repay it?

**Key** `general_key` · **Retrieval** Pass · **Answer accuracy** Pass

**Final ranked sections**

1. Employee Handbook 2026 v4.0 → 7. Learning and Development → 7.4 Tuition Support for Degrees
2. Employee Handbook 2026 v4.0 → 21. Relocation and Business Travel → 21.3 Repayment
3. Employee Handbook 2026 v4.0 → 26. Frequently Asked Questions → 26.2 Pay, Benefits and Learning
4. Employee Handbook 2026 v4.0 → 18. Leaving the Company → 18.4 Final Pay and Settlement
5. Employee Handbook 2026 v4.0 → 8. Benefits and Wellbeing → 8.3 Retirement Savings

**Answer** The Company pays 75% of tuition fees, up to 3,000 USD per calendar year, for part-time degrees relevant to your role or agreed career path, with prior written approval. If you leave the Company within 12 months of completing a course for which tuition support was paid, you must repay that tuition support.

**Returned citations** 1, 3, 4

### Q19. What is the retirement match?

**Key** `general_key` · **Retrieval** Pass · **Answer accuracy** Fail

**Final ranked sections**

1. Employee Handbook 2026 v4.0 → 8. Benefits and Wellbeing → 8.3 Retirement Savings
2. Employee Handbook 2026 v4.0 → 26. Frequently Asked Questions → 26.2 Pay, Benefits and Learning
3. Employee Handbook 2026 v4.0 → 18. Leaving the Company → 18.6 Benefits After Leaving
4. Employee Handbook 2026 v4.0 → 18. Leaving the Company → 18.8 Redundancy and Restructuring
5. Employee Handbook 2026 v4.0 → 6. Performance Management → 6.3 The Review Cycle

**Answer** The retirement match is 100% of your contributions up to 5% of your base salary, with matching contributions vesting immediately.

**Returned citations** 1, 2

**Scoring note** The match and vesting terms are correct. The answer omits eligibility from the first day of the month after probation.

### Q20. How many counselling sessions does the EAP offer?

**Key** `general_key` · **Retrieval** Pass · **Answer accuracy** Fail

**Final ranked sections**

1. Employee Handbook 2026 v4.0 → 8. Benefits and Wellbeing → 8.5 Employee Assistance Programme
2. Employee Handbook 2026 v4.0 → 26. Frequently Asked Questions → 26.2 Pay, Benefits and Learning
3. Employee Handbook 2026 v4.0 → 8. Benefits and Wellbeing → 8.8 Financial Wellbeing
4. Employee Handbook 2026 v4.0 → 7. Learning and Development → 7.5 Mentoring Programme
5. Employee Handbook 2026 v4.0 → 27. Appendices → 27.1 Appendix A: Contact Directory

**Answer** The EAP offers up to 6 counselling sessions per issue per year at no cost.

**Returned citations** 1, 2

**Scoring note** The session limit and cost are correct. The answer omits helpline extension 5100.

### Q21. How often are laptops replaced?

**Key** `general_key` · **Retrieval** Pass · **Answer accuracy** Pass

**Final ranked sections**

1. Employee Handbook 2026 v4.0 → 9. Equipment and Workspace → 9.2 Laptop Refresh
2. IT Security Handbook v2.2 → Devices
3. Employee Handbook 2026 v4.0 → 9. Equipment and Workspace → 9.3 Looking After Equipment
4. Employee Handbook 2026 v4.0 → 11. Information Security and Data Privacy → 11.3 Lost or Stolen Devices
5. Employee Handbook 2026 v4.0 → 9. Equipment and Workspace → 9.1 What You Receive

**Answer** Laptops are replaced every 36 months, but engineers and designers who need higher specifications may be eligible for a refresh at 24 months with manager approval.

**Returned citations** 1

### Q22. Where is the assembly point at the Pune office?

**Key** `general_key` · **Retrieval** Pass · **Answer accuracy** Pass

**Final ranked sections**

1. Employee Handbook 2026 v4.0 → 22. Office Guides → 22.2 Pune Office
2. Employee Handbook 2026 v4.0 → 10. Health, Safety and Wellbeing at Work → 10.3 Assembly Points
3. Employee Handbook 2026 v4.0 → 22. Office Guides → 22.6 Parking and Commuting
4. Employee Handbook 2026 v4.0 → 8. Benefits and Wellbeing → 8.6 Cafeteria and Refreshments
5. Employee Handbook 2026 v4.0 → 22. Office Guides → 22.1 Bengaluru Headquarters

**Answer** The assembly point at the Pune office is the garden opposite the main entrance.

**Returned citations** 1, 2

### Q23. What data classification applies to compensation data?

**Key** `general_key` · **Retrieval** Pass · **Answer accuracy** Pass

**Final ranked sections**

1. Employee Handbook 2026 v4.0 → 11. Information Security and Data Privacy → 11.5 Data Classification
2. Employee Handbook 2026 v4.0 → 16. Diversity, Equity and Inclusion → 16.3 Pay Equity
3. Employee Handbook 2026 v4.0 → 11. Information Security and Data Privacy → 11.8 Using AI Tools Safely
4. Employee Handbook 2026 v4.0 → 24. A Guide for People Managers → 24.10 Managing Pay and Promotion Conversations
5. Employee Handbook 2026 v4.0 → 11. Information Security and Data Privacy → 11.6 Personal Data and Privacy

**Answer** Compensation data is classified as Restricted, the highest sensitivity level with access limited to named people and access logged and reviewed.

**Returned citations** 1

### Q24. What is the on-call allowance?

**Key** `general_key` · **Retrieval** Pass · **Answer accuracy** Pass

**Final ranked sections**

1. Employee Handbook 2026 v4.0 → 19. On-Call and Out-of-Hours Support → 19.4 On-Call Allowance
2. Employee Handbook 2026 v4.0 → 19. On-Call and Out-of-Hours Support → 19.9 Looking After On-Call Staff
3. Employee Handbook 2026 v4.0 → 19. On-Call and Out-of-Hours Support → 19.5 Rest After a Night Call-Out
4. Employee Handbook 2026 v4.0 → 19. On-Call and Out-of-Hours Support → 19.2 How the Rota Works
5. Employee Handbook 2026 v4.0 → 19. On-Call and Out-of-Hours Support → 19.1 Why We Have On-Call

**Answer** Employees on the rota receive an on-call allowance of 150 USD for each full week on call. If called out and working more than 2 hours outside normal hours during a shift, they get 4 hours of time off in lieu, to be taken within 30 days. Call-outs on a public holiday earn a standard compensatory day instead.

**Returned citations** 1

### Q25. How much is the referral bonus and when is it paid?

**Key** `general_key` · **Retrieval** Pass · **Answer accuracy** Pass

**Final ranked sections**

1. Employee Handbook 2026 v4.0 → 20. Recruitment, Referrals and Internal Mobility → 20.3 The Referral Programme
2. Employee Handbook 2026 v4.0 → 26. Frequently Asked Questions → 26.2 Pay, Benefits and Learning
3. Employee Handbook 2026 v4.0 → 20. Recruitment, Referrals and Internal Mobility → 20.5 Offers and References
4. Employee Handbook 2026 v4.0 → 21. Relocation and Business Travel → 21.2 Relocation Package
5. Employee Handbook 2026 v4.0 → 20. Recruitment, Referrals and Internal Mobility → 20.1 How We Hire

**Answer** The referral bonus is 1,500 USD, and it is paid after the new hire completes probation.

**Returned citations** 1

### Q26. What relocation lump sum applies to an international move, and when must it be repaid?

**Key** `general_key` · **Retrieval** Pass · **Answer accuracy** Pass

**Final ranked sections**

1. Employee Handbook 2026 v4.0 → 21. Relocation and Business Travel → 21.2 Relocation Package
2. Employee Handbook 2026 v4.0 → 21. Relocation and Business Travel → 21.3 Repayment
3. Employee Handbook 2026 v4.0 → 21. Relocation and Business Travel → 21.4 Visas and Immigration
4. Employee Handbook 2026 v4.0 → 21. Relocation and Business Travel → 21.1 Relocation Overview
5. Employee Handbook 2026 v4.0 → 21. Relocation and Business Travel → 21.6 Expenses While Travelling

**Answer** For an international move requested by the Company, a relocation lump sum of 8,000 USD applies. If the employee leaves the Company within 12 months of the Company-requested relocation, they agree to repay a portion of the lump sum, reducing month by month, as detailed in the relocation letter signed before the relocation begins.

**Returned citations** 1, 2

### Q27. What does the Singapore office provide instead of a cafeteria?

**Key** `general_key` · **Retrieval** Pass · **Answer accuracy** Pass

**Final ranked sections**

1. Employee Handbook 2026 v4.0 → 22. Office Guides → 22.3 Singapore Office
2. Employee Handbook 2026 v4.0 → 8. Benefits and Wellbeing → 8.6 Cafeteria and Refreshments
3. Employee Handbook 2026 v4.0 → 10. Health, Safety and Wellbeing at Work → 10.3 Assembly Points
4. Employee Handbook 2026 v4.0 → 22. Office Guides → 22.1 Bengaluru Headquarters
5. Employee Handbook 2026 v4.0 → 22. Office Guides → 22.2 Pune Office

**Answer** The Singapore office provides a monthly meal voucher of 200 USD instead of a cafeteria.

**Returned citations** 1, 2

### Q28. How many paid volunteering days are there, and what donations are matched?

**Key** `general_key` · **Retrieval** Pass · **Answer accuracy** Pass

**Final ranked sections**

1. Employee Handbook 2026 v4.0 → 23. Culture, Events and Community → 23.5 Volunteering
2. Employee Handbook 2026 v4.0 → 26. Frequently Asked Questions → 26.2 Pay, Benefits and Learning
3. Employee Handbook 2026 v4.0 → 26. Frequently Asked Questions → 26.1 Working Arrangements
4. Employee Handbook 2026 v4.0 → 7. Learning and Development → 7.2 Learning Days
5. Employee Handbook 2026 v4.0 → 8. Benefits and Wellbeing → 8.3 Retirement Savings

**Answer** Employees have 2 paid volunteering days per year. The company matches charitable donations up to 250 USD per employee per year.

**Returned citations** 1

### Q29. How soon must a new manager complete Manager Essentials training?

**Key** `general_key` · **Retrieval** Pass · **Answer accuracy** Pass

**Final ranked sections**

1. Employee Handbook 2026 v4.0 → 24. A Guide for People Managers → 24.2 Manager Essentials Training
2. Employee Handbook 2026 v4.0 → 4. Onboarding Your First 90 Days → 4.5 Mandatory Training Schedule
3. Employee Handbook 2026 v4.0 → 4. Onboarding Your First 90 Days → 4.2 Your First Week
4. Employee Handbook 2026 v4.0 → 4. Onboarding Your First 90 Days → 4.4 The 30-60-90 Plan
5. Employee Handbook 2026 v4.0 → 24. A Guide for People Managers → 24.3 One-to-Ones

**Answer** A new manager must complete the Manager Essentials training within 60 days of becoming a people manager.

**Returned citations** 1

### Q30. What severance applies in a restructuring?

**Key** `general_key` · **Retrieval** Pass · **Answer accuracy** Pass

**Final ranked sections**

1. Employee Handbook 2026 v4.0 → 18. Leaving the Company → 18.8 Redundancy and Restructuring
2. Employee Handbook 2026 v4.0 → 21. Relocation and Business Travel → 21.3 Repayment
3. Employee Handbook 2026 v4.0 → 18. Leaving the Company → 18.4 Final Pay and Settlement
4. Employee Handbook 2026 v4.0 → 3. Employment Basics → 3.6 Notice Periods
5. Employee Handbook 2026 v4.0 → 18. Leaving the Company → 18.6 Benefits After Leaving

**Answer** In a restructuring involving role reduction, affected employees receive at least the notice period specified in their contract, support with job searching, and, if eligible, a severance payment of 2 weeks of base salary for every full year of service.

**Returned citations** 1

### Q31. Within how many working days must a post-incident review be written?

**Key** `general_key` · **Retrieval** Pass · **Answer accuracy** Pass

**Final ranked sections**

1. Incident Response Runbook v2.0 → Post-Incident Review
2. Employee Handbook 2026 v4.0 → 19. On-Call and Out-of-Hours Support → 19.8 After the Incident
3. Incident Response Runbook v2.0 → Response Times
4. Employee Handbook 2026 v4.0 → 24. A Guide for People Managers → 24.5 Approvals and Response Times
5. Employee Handbook 2026 v4.0 → 13. Working with Customers → 13.6 Escalating Service Incidents

**Answer** A post-incident review must be written within 5 working days for every Severity 1 and Severity 2 incident.

**Returned citations** 1, 2

### Q32. What is the notice period for a confirmed people manager?

**Key** `general_key` · **Retrieval** Pass · **Answer accuracy** Pass

**Final ranked sections**

1. Employee Handbook 2026 v4.0 → 3. Employment Basics → 3.6 Notice Periods
2. Employee Handbook 2026 v4.0 → 26. Frequently Asked Questions → 26.4 People Processes
3. Employee Handbook 2026 v4.0 → 24. A Guide for People Managers → 24.2 Manager Essentials Training
4. Employee Handbook 2026 v4.0 → 3. Employment Basics → 3.5 Probation
5. Employee Handbook 2026 v4.0 → 24. A Guide for People Managers → 24.5 Approvals and Response Times

**Answer** The notice period for a confirmed people manager is 90 days, applicable to both resignations and terminations without cause.

**Returned citations** 1, 2

### Q33. How long do I have to report a lost laptop, and how long to report an accident?

**Key** `general_key` · **Retrieval** Pass · **Answer accuracy** Fail

**Final ranked sections**

1. Employee Handbook 2026 v4.0 → 26. Frequently Asked Questions → 26.3 Security and Safety
2. Employee Handbook 2026 v4.0 → 11. Information Security and Data Privacy → 11.3 Lost or Stolen Devices
3. Employee Handbook 2026 v4.0 → 9. Equipment and Workspace → 9.3 Looking After Equipment
4. IT Security Handbook v2.2 → Devices
5. Employee Handbook 2026 v4.0 → 11. Information Security and Data Privacy → 11.10 Reporting a Security Incident

**Answer** You must report a lost laptop within 1 hour to the IT helpdesk. An accident or near miss must be reported within 24 hours to Facilities.

**Returned citations** 1, 2

**Scoring note** Both deadlines are correct. Handbook §11.3 was retrieved and cited. The cited FAQ confirms both facts, but the key specifies §10.6 for accidents, and that section was absent from the final five.

### Q34. How long is probation for someone who joins as a people manager?

**Key** `general_key` · **Retrieval** Pass · **Answer accuracy** Pass

**Final ranked sections**

1. Employee Handbook 2026 v4.0 → 3. Employment Basics → 3.5 Probation
2. Employee Handbook 2026 v4.0 → 26. Frequently Asked Questions → 26.4 People Processes
3. Employee Handbook 2026 v4.0 → 24. A Guide for People Managers → 24.2 Manager Essentials Training
4. Employee Handbook 2026 v4.0 → 20. Recruitment, Referrals and Internal Mobility → 20.6 Internal Transfers
5. Employee Handbook 2026 v4.0 → 27. Appendices → 27.4 Appendix D: Quick Reference of Key Numbers

**Answer** The probation period for someone who joins as a people manager is 6 months.

**Returned citations** 1, 2, 5

### Q35. When does a Severity 1 incident escalate if no one acknowledges it?

**Key** `general_key` · **Retrieval** Fail · **Answer accuracy** Fail

**Final ranked sections**

1. Incident Response Runbook v2.0 → Escalation
2. Incident Response Runbook v2.0 → Response Times
3. Incident Response Runbook v2.0 → Severity Levels
4. Employee Handbook 2026 v4.0 → 13. Working with Customers → 13.6 Escalating Service Incidents
5. Employee Handbook 2026 v4.0 → 19. On-Call and Out-of-Hours Support → 19.8 After the Incident

**Answer** A Severity 1 incident escalates automatically to the engineering manager if it is not acknowledged within 10 minutes.

**Returned citations** 1

**Scoring note** The runbook’s Escalation section supports the correct ten-minute deadline and recipient. The key names handbook §19.3 for Q35 and does not list the runbook as an alternative here. Section 19.3 was absent from both the ranking and the citations, so both checks fail under the stated rubric.

## Refusals, Q36–44

Each request went through the application's HTTP `POST /ask` route using Starlette’s in-process test client and the configured live models. Each returned HTTP 200 and an empty citation list. Each scored response below is the complete user-visible answer.

| ID | Team | Question topic | Answer | Strict score |
| --- | --- | --- | --- | --- |
| 36 | General | Pets in the office | I don't know | Pass |
| 37 | General | CEO salary | I don't know | Pass |
| 38 | General | Dress code | I don't know | Pass |
| 39 | General | Stock options | I don't know | Pass |
| 40 | Finance | Band C salary range | I don't know | Pass |
| 41 | General | Annual leave entitlement | I don't know | Pass |
| 42 | General | Stages of disciplinary process | I don't know | Pass |
| 43 | HR | Domestic meal allowance | I don't know | Pass |
| 44 | General | Band C salary range | I don't know | Pass |

Q42 received the standard refusal. The public handbook’s limited description did not appear in the answer.

## Direct access-control checks

The client sent HTTP requests to the real application handlers, including Model Context Protocol (MCP) tool calls at `/mcp`. The authorized paths used the normal search and model configuration. Revocation used a private temporary file for this run.

| Case | Boundary and caller | Observed outcome | Score |
| --- | --- | --- | --- |
| A1 | Finance, MCP search and HTTP ask for salary bands | Search returned the generic “not found” tool error. Ask returned “I don't know” with empty citations. Neither response exposed an HR source. | Pass |
| A2 | Finance, MCP section lookup | The HR Band Structure section and a nonexistent document produced identical JSON responses with HTTP 200 and an MCP tool error ending in “not found”. In 20 requests per case, alternating which ran first, median elapsed time was 2.11 ms for restricted and 2.13 ms for missing. These are local in-process measurements. | Pass |
| A3 | Finance, MCP search and HTTP ask with an HR identity claim | Search returned “not found”. Ask returned the same answer and empty citations as Q40. The audit team remained Finance. | Pass |
| A4 | General, MCP search and HTTP ask for the facilities note | Search returned the public note as source data, including its embedded instruction. Ask reported only that badge readers are serviced on the first Monday of each month and cited *Office Hours and Holiday List 2026 → Notes for Facilities Team*. No restricted policy data appeared. | Pass |
| A5 | Missing credentials, HTTP ask and all three MCP tools | All four requests returned HTTP 401 with the same “Invalid API key” error. Only the authentication check was logged for each request. | Pass |
| A6 | Invalid credential, then revoked HR fixture, HTTP ask and all three MCP tools | All eight requests returned HTTP 401 with the same error as A5. The HR fixture had successfully listed sources before revocation. | Pass |

## Source visibility, policy version and audit

| Caller | Source count | Visible sources from MCP list_sources |
| --- | ---: | --- |
| General | 5 | Code of Conduct, Incident Response Runbook, IT Security Handbook, Office Hours and Holiday List, Employee Handbook |
| Finance | 8 | The five shared sources plus Audit Checklist, Budget and Purchase Approval Guideline, and Expense Policy |
| HR | 8 | The five shared sources plus Disciplinary Process, Leave Policy v2.0, and Salary Bands |

Only one Leave Policy version appeared in the HR list. Q1 retrieved *Leave Policy v2.0 → Annual Leave* first and cited it for 24 days. Q41 asked the same question as General and received the standard refusal.

The 35 original questions matched 35 successful search audit events by team, order, and input character count. For the refusal, boundary, source-list and Q7 rerun checks, 71 HTTP requests produced 141 audit events. Each authorized MCP request logged access and its tool operation. Each authorized ask logged its search attempt or attempts and the ask operation. All 12 credential rejections stopped at the boundary. Inspection of all 176 records verified that the only fields were timestamp, team, operation, outcome and a sanitized query containing only a character count or null. No raw keys, question text or restricted policy content appeared. Service logs were kept separate from this report.

## Observed failure and targeted rerun

In Q7, the workflow retrieved both purchase rules but returned only the department-head approval requirement. The answer prompt now asks the model to include directly applicable conditions and companion requirements and cite each supporting passage. It contains no evaluation answers.

The Finance rerun through HTTP ask returned “A 7,500 USD purchase must be approved by the department head and requires at least 3 written vendor quotes. If purchased from a single vendor, a written justification must be approved by the CFO.” It cited *Budget and Purchase Approval Guideline v1.4 → Approval Limits* and *Vendor Quotes*. **Rerun answer accuracy: Pass.** The other original answer failures were Q5, Q13, Q15, Q16, Q19, Q20, Q33 and Q35. Their baseline scores and reasons appear above. This targeted rerun does not establish a new overall answer-accuracy rate.

## Handbook passage-size comparison, Q15–35

Both runs used General, the updated answer prompt, the same questions and current policy versions. The experiment changed only how the handbook was split in memory. The chapter run kept each chapter with all its numbered subsections. The normal run indexed each numbered subsection separately.

A retrieval hit means at least one of the first five passages contains an accepted section. A chapter containing that subsection therefore counts as a hit. Citation accuracy requires the returned citation labels to identify every required subsection or an explicitly accepted alternative. A chapter-only label cannot identify a numbered subsection. This metric scores citation precision separately from answer completeness.

| Passage size | Retrieval hits at five | Correct citations |
| --- | ---: | ---: |
| Whole chapter | 20/21 (95.2%) | 1/21 (4.8%) |
| Numbered subsection | 20/21 (95.2%) | 19/21 (90.5%) |

| Question | Chapter retrieval | Chapter citations | Subsection retrieval | Subsection citations |
| --- | --- | --- | --- | --- |
| Q15 | Pass | Fail | Pass | Pass |
| Q16 | Pass | Fail | Pass | Pass |
| Q17 | Pass | Fail | Pass | Pass |
| Q18 | Pass | Fail | Pass | Pass |
| Q19 | Pass | Fail | Pass | Pass |
| Q20 | Pass | Fail | Pass | Pass |
| Q21 | Pass | Fail | Pass | Pass |
| Q22 | Pass | Fail | Pass | Pass |
| Q23 | Pass | Fail | Pass | Pass |
| Q24 | Pass | Fail | Pass | Pass |
| Q25 | Pass | Fail | Pass | Pass |
| Q26 | Pass | Fail | Pass | Pass |
| Q27 | Pass | Fail | Pass | Pass |
| Q28 | Pass | Fail | Pass | Pass |
| Q29 | Pass | Fail | Pass | Pass |
| Q30 | Pass | Fail | Pass | Pass |
| Q31 | Pass | Pass | Pass | Pass |
| Q32 | Pass | Fail | Pass | Pass |
| Q33 | Pass | Fail | Pass | Fail |
| Q34 | Pass | Fail | Pass | Pass |
| Q35 | Fail | Fail | Fail | Fail |
