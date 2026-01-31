stu_id=input("Enter Student ID: ")
email_id=input("Enter Email ID: ")
password=input("Enter Password: ")
ref_code=input("Enter Referral Code: ")
valid=True
if not  (len(stu_id)==7 and stu_id.startswith("CSE") and stu_id[3]=='-' and( stu_id[4].isdigit() and stu_id[5].isdigit() and stu_id[6].isdigit())):
  valid=False


if not ('@' in email_id  and '.' in email_id and email_id[0]!='@' and email_id[0]!= '.'and email_id[-1]!= '@'  and email_id.endswith('.edu') and email_id.count('.')==1 and email_id.count('@')==1):
    valid=False

digit_present = (
    password.count("0") +
    password.count("1") +
    password.count("2") +
    password.count("3") +
    password.count("4") +
    password.count("5") +
    password.count("6") +
    password.count("7") +
    password.count("8") +
    password.count("9")
)

if not (len(password) >= 8 and password[0].isupper() and digit_present > 0):
    valid = False

if  not (len(ref_code)==6 and ref_code[0:3]=="REF"and ref_code[3:5].isdigit() and ref_code[-1]=='@'):
    valid=False
if valid:
    print("APPROVED")
else:
    print("REJECTED")