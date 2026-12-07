

def validate_email(email):
    
    errors = []
    
    if not email:
        errors.append("your email can not be empty!")
    
    else :
        if  "@" not in email:
            errors.append( "Missing @")
    
    
        if "." not in email:
            errors.append( "Missing dot")
        
        
    return errors
         
    

def format_errors(errors):
    
    print("Errors Found:")
    
    for error in errors:
        print(f"- {error}")
        
        


def create_email(sender_email):
    
    recipient = input("Enter recipient: ")
        
    subject = input("Enter subject: ")
    
    message = input("Enter message: ")
    
    return f"\n---------EMAIL PREVIEW--------- \n To: {recipient}\n From: {sender_email} \n Subject: {subject}\n Message: {message} \n-------------------------------\n"
    
        

def get_confirmation():
    
    answar = input("Do you want to confirm this email? (yes/no): ").lower()
    
    while answar not in ["yes" , "no"]:
        answar = input("Please enter yes or no: ").lower()
        
    if answar == "yes":
        
        return True
    
    else :
        return False
    



email = input("Enter your email: ")
error = validate_email(email)

if not error:
    
    print("Email is valid.")
    preview = create_email(email)
    print(preview)
    
    
    
    confirmed = get_confirmation()
    
    if confirmed:
        print("Email is confirmed!")
        
    else :
        print("Email is cancelled.")
    
    
else :
    
    format_errors(error)
    
    
        

