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
        "red_flags": "The address phishcommunitybank-secure.com is not a bank you hold an account with"
                     "|No name on it, just Hello"
                     "|Closed in 24 hours unless you act"
                     "|The link actually lands on verify-portal.info"
                     "|Banks don't send a link for you to type your password into",
        "explanation": "A bank that already has your phone number will not ask you to re-enter your password "
                       "through a link. Shut the email and go to the bank's site yourself, or call the number "
                       "printed on your card.",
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
                     "|No link, no attachment, nothing to sign"
                     "|Points at the portal you already use and an office you can walk into",
        "explanation": "An ordinary reminder from HR. Nobody asks for a password and there is nothing to "
                       "click.",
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
        "red_flags": "phish-awareness.co is one character off our domain and ends in .co"
                     "|Payment to a brand new vendor, pushed through the same day"
                     "|Asks for silence until it is finished"
                     "|Says she cannot take calls, which blocks the easy check",
        "explanation": "Criminals impersonate executives because employees do not push back on the boss. "
                       "Every payment request that arrives by email gets confirmed on a number you already "
                       "have, and it still goes through the usual approvals.",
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
                     "|Two hours until lockout"
                     "|Link text shows our site"
                     "|Destination is login-check.net"
                     "|No name on the greeting"
                     "|IT has never sent a sign-in link by email",
        "explanation": "They copied our web address into the visible text and sent the click somewhere "
                       "else. If a password change is really due, start from the intranet, or call IT at "
                       "extension 4357.",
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
                     "|A maintenance notice with nothing to click"
                     "|Gives the internal extension instead of a link",
        "explanation": "Planned outage notices look like this: a time window, no action, no link.",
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
                     "|The invoice is a zip file"
                     "|Late fee used to create a Friday panic"
                     "|No amount, no purchase order, no contact name",
        "explanation": "Fake invoices exist to get you to unzip something. If accounting does not recognize "
                       "the vendor, leave the file closed and pass the email to IT.",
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
                     "|Dear Customer"
                     "|$1.99 is small on purpose, so paying it feels harmless"
                     "|48 hours to decide"
                     "|parceldelivery-track.info is not a courier you use",
        "explanation": "The tiny fee is the product here, not the parcel. It buys them a card number. If "
                       "you are expecting a delivery, look it up on the courier's own site with the tracking "
                       "number from your receipt.",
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
                     "|Two short sentences, nothing attached"
                     "|Sends you to a system you already log into",
        "explanation": "Short and boring is usually the right answer for internal admin mail.",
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
        "red_flags": "A free Gmail address standing in for a company one"
                     "|Gift card codes are untraceable cash"
                     "|Reimbursement promised later"
                     "|No calls allowed, which is exactly how you would check",
        "explanation": "No manager has ever needed an employee to buy gift cards with their own money. Call "
                       "Tom on the number you already have, or ask him in person next time you see him.",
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
                     "|A file called Bonus_List is built to be irresistible"
                     "|Shared documents should not need your password"
                     "|The link ends up at doc-view.ru"
                     "|No note from Linda saying what the file is",
        "explanation": "File sharing notices work because being included feels personal. If the page asks "
                       "for your company password, it has told you what it is after.",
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
                     "|Nothing to click and nothing to send",
        "explanation": "Company safety notices read like this. There is nothing here to act on.",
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
        "red_flags": "No contest was ever entered"
                     "|A prize that needs your date of birth"
                     "|Midnight deadline"
                     "|employee-perks-center.com is not a company we work with"
                     "|Flattery used as the hook",
        "explanation": "A prize you did not enter is data collection with a bow on it. Date of birth and "
                       "home address are enough to open accounts in your name.",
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
                     "|An invitation, not a request"
                     "|Optional detail you can also give in person",
        "explanation": "An invite from a real internal address, with no links and nothing to sign.",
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
                     "|A voicemail delivered as an .html file, not audio"
                     "|No name, no department, no hint of who called"
                     "|Our phone system leaves messages on the handset",
        "explanation": "An .html attachment opens a web page, usually a fake login screen. Listen to the "
                       "message on your desk phone instead.",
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
