import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import create_app, db
from app.models import Scenario, Attempt


scenarios = [
    {
        "sender_name": "Brightside Bank Security",
        "sender_email": "security@brightsidebank-alerts.com",
        "subject": "URGENT: Your account has been suspended",
        "is_phishing": True,
        "body": """
<p>Dear Customer,</p>
<p>We have detected suspicious activity on your account. For your protection, your account
has been <strong>suspended</strong>.</p>
<p>To restore access, you must verify your identity within <strong>24 hours</strong> or your
account will be permanently closed.</p>
<p><a href="#" class="fake-link" title="http://brightsidebank-alerts.com.secure-verify.info/login">Click here to verify your password</a></p>
<p>Thank you,<br>Brightside Bank Security Team</p>
""",
        "red_flags": "The sender's address is not from a real bank domain (brightsidebank-alerts.com)"
                     "|Generic greeting: \"Dear Customer\" instead of your name"
                     "|Scary threat and a 24-hour deadline to make you rush"
                     "|Asks you to verify your password through a link"
                     "|The link really goes to secure-verify.info, not the bank",
        "explanation": "Banks will never ask you to verify your password through an email link. "
                       "If you are worried about your account, type the bank's website address "
                       "yourself or call the number on the back of your card.",
    },
    {
        "sender_name": "Human Resources",
        "sender_email": "hr@brightsidelogistics.com",
        "subject": "Reminder: Benefits open enrollment ends Nov 30",
        "is_phishing": False,
        "body": """
<p>Hello everyone,</p>
<p>This is a friendly reminder that open enrollment for 2027 health and dental benefits ends on
<strong>November 30</strong>.</p>
<p>To review or change your benefits, log in to the HR portal the way you normally do from the
company intranet. If you would like help, stop by the HR office on the second floor any weekday
between 9 AM and 4 PM.</p>
<p>If you do not want to make any changes, you don't need to do anything. Your current benefits
will continue.</p>
<p>Thank you,<br>Brightside Logistics Human Resources</p>
""",
        "red_flags": "Sent from our real company domain (@brightsidelogistics.com)"
                     "|Calm tone with no threats or pressure"
                     "|Does not ask for a password or personal information"
                     "|No links to click; tells you to use the normal HR portal"
                     "|Offers a safe way to get help in person",
        "explanation": "This is a normal company reminder. It comes from the real company domain, "
                       "gives a reasonable deadline, and tells you to use the process you already "
                       "know instead of a link in the email.",
    },
    {
        "sender_name": "Linda Carter",
        "sender_email": "linda.carter@brightside-logistics.co",
        "subject": "Quick favor - need this today",
        "is_phishing": True,
        "body": """
<p>Hi,</p>
<p>Are you at your desk? I'm in meetings all day and can't take calls.</p>
<p>I need you to send a wire transfer of <strong>$8,450</strong> to a new vendor today. We are
closing a deal and this has to go out before 3 PM. The bank details are below.</p>
<p>Bank: First Coastal Trust<br>Account: 4410029381<br>Routing: 061000227</p>
<p>Please keep this between us until the deal is announced. Reply when it's done.</p>
<p>Thanks,<br>Linda Carter<br>CEO</p>
""",
        "red_flags": "Look-alike address: brightside-logistics.co has a dash and ends in .co, not .com"
                     "|Unusual request to wire money to a new vendor"
                     "|Pressure: has to be done before 3 PM today"
                     "|Asks you to keep it secret"
                     "|Says she can't take calls so you can't easily check",
        "explanation": "This is a business email compromise (BEC) scam. Attackers pretend to be an "
                       "executive to get money sent quickly. Always confirm payment requests by "
                       "calling the person at a number you already know, and follow the normal "
                       "approval process, even if the request seems to come from the CEO.",
    },
    {
        "sender_name": "IT Help Desk",
        "sender_email": "helpdesk@brightsidelogistics-support.net",
        "subject": "Your password expires in 2 hours",
        "is_phishing": True,
        "body": """
<p>Hello,</p>
<p>Your Brightside Logistics email password will <strong>expire in 2 hours</strong>. After it
expires you will be locked out of your email and all company systems.</p>
<p>To keep your current password, please log in at the link below:</p>
<p><a href="#" class="fake-link" title="http://brightsidelogistics.com.login-check.net/reset">https://brightsidelogistics.com/password-reset</a></p>
<p>IT Help Desk</p>
""",
        "red_flags": "Sent from an outside domain: brightsidelogistics-support.net"
                     "|Time pressure: only 2 hours to act"
                     "|The link text shows our website, but it really goes to login-check.net"
                     "|Our IT department never asks you to log in from an email link",
        "explanation": "The link looks like our company website, but hovering over it shows it goes "
                       "to a different site that would steal your password. When in doubt, contact "
                       "IT at extension 4357 instead of clicking.",
    },
    {
        "sender_name": "IT Department",
        "sender_email": "it@brightsidelogistics.com",
        "subject": "Scheduled email maintenance Saturday 10 PM - 12 AM",
        "is_phishing": False,
        "body": """
<p>Hello everyone,</p>
<p>Company email will be unavailable this <strong>Saturday from 10 PM to 12 AM</strong> while we
install updates to our mail servers.</p>
<p>You don't need to do anything. Any emails sent to you during this time will be delivered
after the maintenance is done.</p>
<p>If you have any questions, please call the IT Help Desk at extension 4357.</p>
<p>Thank you,<br>Brightside Logistics IT Department</p>
""",
        "red_flags": "Sent from our real company domain (@brightsidelogistics.com)"
                     "|Information only, no action required"
                     "|No links or attachments"
                     "|Gives the known IT phone extension (4357) for questions",
        "explanation": "This is a normal notice from IT. It doesn't ask you to click anything, log "
                       "in, or share information. It just tells you what is happening.",
    },
    {
        "sender_name": "Accounts Receivable",
        "sender_email": "billing@fastfreight-invoices.biz",
        "subject": "Overdue Invoice #4821 - Payment Required",
        "is_phishing": True,
        "body": """
<p>Hello,</p>
<p>Our records show that invoice <strong>#4821</strong> is now <strong>30 days past due</strong>.
A late fee of $250 will be added if payment is not received by Friday.</p>
<p>Please open the attached invoice for details and payment instructions.</p>
<p class="attachment">Attachment: Invoice_4821.zip (48 KB)</p>
<p>Regards,<br>Accounts Receivable<br>FastFreight Shipping</p>
""",
        "red_flags": "Unknown vendor we don't do business with"
                     "|The attachment is a .zip file, which can hide harmful programs"
                     "|Threat of a late fee to pressure you"
                     "|Vague details: no amount, no order, no contact name",
        "explanation": "Fake invoices are a common way to get people to open harmful attachments. "
                       "If you don't recognize the vendor or the invoice, don't open the file. "
                       "Forward the email to IT or check with the accounting department.",
    },
]


def seed():
    app = create_app()

    with app.app_context():
        Attempt.query.delete()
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
