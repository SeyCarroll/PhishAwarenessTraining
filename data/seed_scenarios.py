import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import create_app, db
from app.models import Scenario, Attempt, InboxEmail

# red_flags is split on | later, so keep that format when adding emails
scenarios = [
    {
        "sender_name": "Phish Community Bank",
        "sender_email": "alerts@phishcommunitybank-secure.com",
        "subject": "Access limited on your account",
        "is_phishing": True,
        "body": """
<p>Hello,</p>
<p>We limited access to your account after a sign-in from an unrecognized device.</p>
<p>Confirm the activity within 24 hours. Accounts left unconfirmed are closed for security.</p>
<p><a href="#" class="fake-link" title="http://phishcommunitybank-secure.com.verify-portal.info/signin">Confirm activity</a></p>
<p>Phish Community Bank, Member FDIC</p>
""",
        "red_flags": "phishcommunitybank-secure.com is not a bank you have an account with"
                     "|No name on it, just Hello"
                     "|You have 24 hours before the account closes"
                     "|The link actually goes to verify-portal.info"
                     "|Banks do not email a link for you to type your password into",
        "explanation": "Banks will not send a link for you to re-enter your password. Close the email and "
                       "open the bank's site yourself, or call the number on the back of your card.",
    },
    {
        "sender_name": "Human Resources",
        "sender_email": "hr@phishawareness.com",
        "subject": "Benefits enrollment closes Nov 30",
        "is_phishing": False,
        "body": """
<p>Hi all,</p>
<p>Open enrollment for the 2027 health and dental plans closes on November 30. Changes are made
through the HR portal on the intranet, same as last year.</p>
<p>Questions? The HR office on the second floor is open 9 to 4 on weekdays.</p>
<p>No action needed if you are keeping your current elections.</p>
<p>Phish Awareness Human Resources</p>
""",
        "red_flags": "Comes from our own domain, @phishawareness.com"
                     "|Nothing to click and nothing to sign"
                     "|Points at the HR portal you already use, and at an office you can walk into",
        "explanation": "This is a normal HR reminder. There is nothing to click and nobody asks for a "
                       "password.",
    },
    {
        "sender_name": "Linda Carter",
        "sender_email": "l.carter@phish-awareness.co",
        "subject": "Transfer needed before close of business",
        "is_phishing": True,
        "body": """
<p>Are you around? I'm in meetings until 4.</p>
<p>We're closing a deal and I need $8,450 wired to a new vendor today, before the banks close.
Details below.</p>
<p>First Coastal Trust<br>Account 4410029381<br>Routing 061000227</p>
<p>Keep this quiet until we announce it. Text me when it's done.</p>
<p>Linda</p>
""",
        "red_flags": "phish-awareness.co has a dash in it and ends in .co"
                     "|Wire transfer to a brand new vendor, same day"
                     "|She wants it kept quiet until it is finished"
                     "|She cannot take calls, so checking gets harder",
        "explanation": "This kind of scam impersonates an executive because people do not like pushing back "
                       "on the boss. Payment requests that arrive by email get confirmed on a number you "
                       "already have, and they still go through the usual approvals.",
    },
    {
        "sender_name": "IT Help Desk",
        "sender_email": "helpdesk@phishawareness-support.net",
        "subject": "Password expires in 2 hours",
        "is_phishing": True,
        "body": """
<p>Hi,</p>
<p>Your Phish Awareness email password expires in 2 hours. Once it does, you will be locked out of
email and every system that uses single sign-on.</p>
<p>Keep your current password by signing in below:</p>
<p><a href="#" class="fake-link" title="http://phishawareness.com.login-check.net/reset">https://phishawareness.com/password-reset</a></p>
<p>IT Help Desk</p>
""",
        "red_flags": "Sent from phishawareness-support.net"
                     "|You have two hours before a lockout"
                     "|The link text shows our site"
                     "|The link itself goes to login-check.net"
                     "|No name on the greeting"
                     "|IT does not email sign-in links",
        "explanation": "The visible link says our site, but the click goes somewhere else. If a password "
                       "change is really due, start at the intranet, or call IT at extension 4357.",
    },
    {
        "sender_name": "IT Department",
        "sender_email": "it@phishawareness.com",
        "subject": "Email down Saturday, 10 PM to midnight",
        "is_phishing": False,
        "body": """
<p>Hello everyone,</p>
<p>Mail servers get patched this Saturday between 10 PM and midnight. Email will be unavailable
during that window. Anything sent to you arrives once the work is finished.</p>
<p>Nothing to do on your end. Call extension 4357 if something looks wrong afterwards.</p>
<p>Phish Awareness IT</p>
""",
        "red_flags": "Real domain, @phishawareness.com"
                     "|There is nothing to click or reply to"
                     "|Gives the internal extension instead of a link",
        "explanation": "This is what a planned outage looks like: a date, a time window, and no action for "
                       "you to take.",
    },
    {
        "sender_name": "Accounts Receivable",
        "sender_email": "billing@fastfreight-invoices.biz",
        "subject": "Invoice 4821 is 30 days past due",
        "is_phishing": True,
        "body": """
<p>Hello,</p>
<p>Invoice 4821 shows as unpaid for 30 days. A $250 late fee applies if payment is not received by
Friday.</p>
<p>Open the attached invoice for the amount and remittance details.</p>
<p class="attachment">Attachment: Invoice_4821.zip (48 KB)</p>
<p>FastFreight Shipping, Accounts Receivable</p>
""",
        "red_flags": "A vendor we do not buy from"
                     "|The invoice is a .zip"
                     "|A Friday late fee to make you hurry"
                     "|No amount, no PO number, and nobody's name on it",
        "explanation": "Fake invoices are sent to get you to unzip something. If accounting does not know "
                       "the vendor, leave the file closed and hand the email to IT.",
    },
    {
        "sender_name": "Parcel Delivery Service",
        "sender_email": "notice@parceldelivery-track.info",
        "subject": "We missed you: reschedule your delivery",
        "is_phishing": True,
        "body": """
<p>Dear Customer,</p>
<p>Our driver tried to deliver your parcel today and nobody was available to sign.</p>
<p>Reschedule within 48 hours and pay the $1.99 redelivery fee, or the parcel goes back to the
sender.</p>
<p><a href="#" class="fake-link" title="http://parceldelivery-track.info/pay-fee">Reschedule delivery</a></p>
<p>Parcel Delivery Service</p>
""",
        "red_flags": "You are not waiting on a parcel"
                     "|Starts with Dear Customer"
                     "|$1.99 is small on purpose, so paying it feels harmless"
                     "|48 hours to decide"
                     "|parceldelivery-track.info is not a courier you use",
        "explanation": "The $1.99 is the whole reason this email exists. Paying it hands over a card "
                       "number. If you are waiting on a delivery, look it up on the courier's site with the "
                       "tracking number from your receipt.",
    },
    {
        "sender_name": "Payroll Department",
        "sender_email": "payroll@phishawareness.com",
        "subject": "Timesheets due Friday",
        "is_phishing": False,
        "body": """
<p>Reminder: timesheets for this pay period are due Friday at 5 PM in the timekeeping system.</p>
<p>Talk to your supervisor about hours, or stop by payroll with anything else.</p>
""",
        "red_flags": "Our own domain"
                     "|Two sentences and no attachment"
                     "|Sends you to a system you already log into",
        "explanation": "Nothing unusual here. It is short, there is no attachment, and it points at the "
                       "system payroll already uses.",
    },
    {
        "sender_name": "Tom Reed",
        "sender_email": "tom.reed.phishawareness@gmail.com",
        "subject": "Quick favor",
        "is_phishing": True,
        "body": """
<p>Hey,</p>
<p>Stuck in a client meeting all afternoon. Can you grab five $100 gift cards and send me the
codes off the back? I'll square up with you tonight.</p>
<p>Don't call, I can only text between sessions.</p>
<p>Tom<br>Shipping</p>
""",
        "red_flags": "A free Gmail address instead of a company one"
                     "|Gift card codes are as good as cash and cannot be traced"
                     "|He says he will pay you back later"
                     "|No calls allowed, which is exactly how you would check",
        "explanation": "Managers do not ask staff to buy gift cards with their own money. Call Tom on the "
                       "number you have, or ask him in person next time you see him.",
    },
    {
        "sender_name": "Phish Awareness File Share",
        "sender_email": "docs-share@phishawareness-files.com",
        "subject": "Linda Carter shared 2027_Bonus_List.xlsx with you",
        "is_phishing": True,
        "body": """
<p>Linda Carter has shared a file with you.</p>
<p><strong>2027_Bonus_List.xlsx</strong></p>
<p>This document is confidential. Sign in with your company email and password to open it.</p>
<p><a href="#" class="fake-link" title="http://phishawareness-files.com.doc-view.ru/signin">Open document</a></p>
""",
        "red_flags": "phishawareness-files.com borrows our name and adds a word"
                     "|Bonus_List is the kind of file name people click"
                     "|A shared document should not need your password"
                     "|The link goes to doc-view.ru"
                     "|No note from Linda about what the file is",
        "explanation": "Shared-file notices work because being included feels personal. If the page asks "
                       "for your company password, it is not a file share.",
    },
    {
        "sender_name": "Facilities",
        "sender_email": "facilities@phishawareness.com",
        "subject": "Fire drill Wednesday at 10",
        "is_phishing": False,
        "body": """
<p>We run the annual fire drill on Wednesday at 10 AM. When the alarm sounds, use the nearest exit
and assemble in the north lot.</p>
<p>Expect about 15 minutes outside.</p>
<p>Phish Awareness Facilities</p>
""",
        "red_flags": "Real domain"
                     "|Nothing to click, nothing to send",
        "explanation": "This is an ordinary safety notice. There is nothing to act on.",
    },
    {
        "sender_name": "Employee Rewards",
        "sender_email": "rewards@employee-perks-center.com",
        "subject": "You've won a $500 gift card",
        "is_phishing": True,
        "body": """
<p>Congratulations!</p>
<p>You are this month's winner of a $500 gift card, chosen from all employees.</p>
<p>Fill in the short form with your name, home address, and date of birth to receive it. The offer
expires at midnight.</p>
<p><a href="#" class="fake-link" title="http://employee-perks-center.com/claim-prize">Claim your prize</a></p>
""",
        "red_flags": "You never entered a contest"
                     "|A prize that wants your date of birth"
                     "|Midnight deadline"
                     "|employee-perks-center.com is not a company we deal with"
                     "|The compliment is the hook",
        "explanation": "You cannot win a contest you did not enter. Date of birth and home address are "
                       "enough to open accounts in your name.",
    },
    {
        "sender_name": "Human Resources",
        "sender_email": "hr@phishawareness.com",
        "subject": "Holiday lunch, Dec 18 at noon",
        "is_phishing": False,
        "body": """
<p>Join us for the company holiday lunch on Thursday, December 18 at noon in the main break room.
Food is provided.</p>
<p>Reply here or stop by HR if you have an allergy we should know about.</p>
<p>Phish Awareness HR</p>
""",
        "red_flags": "Sent from hr@phishawareness.com"
                     "|It is an invitation and asks for nothing"
                     "|The allergy detail can also be given in person",
        "explanation": "An invite from a real internal address. No links, nothing to sign.",
    },
    {
        "sender_name": "Voicemail System",
        "sender_email": "voicemail@phishawareness-voip.net",
        "subject": "New voicemail, 0:42",
        "is_phishing": True,
        "body": """
<p>You have one new voicemail.</p>
<p>From: (555) 019-2284<br>Length: 0:42</p>
<p>Open the attachment to listen.</p>
<p class="attachment">Attachment: Voicemail_0412.html (12 KB)</p>
""",
        "red_flags": "phishawareness-voip.net is not our phone system"
                     "|A voicemail that arrives as an .html file"
                     "|No name or department, and no clue who called"
                     "|Our phone system leaves messages on the handset",
        "explanation": "An .html attachment opens a web page, and that page is usually a fake login screen. "
                       "Check the message on your desk phone instead.",
    },
]


def seed():
    app = create_app()

    with app.app_context():
        Attempt.query.delete()
        InboxEmail.query.delete()
        Scenario.query.delete()

        for info in scenarios:
            scenario = Scenario(
                sender_name=info["sender_name"],
                sender_email=info["sender_email"],
                subject=info["subject"],
                body=info["body"],
                is_phishing=info["is_phishing"],
                red_flags=info["red_flags"],
                explanation=info["explanation"],
            )
            db.session.add(scenario)

        db.session.commit()
        print(f"Added {len(scenarios)} practice emails to the database.")

        for info in scenarios:
            if info["is_phishing"]:
                kind = "Phishing"
            else:
                kind = "Legitimate"
            print(f"  [{kind}] {info['subject']}")


if __name__ == "__main__":
    seed()
