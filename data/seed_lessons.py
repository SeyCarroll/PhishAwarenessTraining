import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import create_app, db
from app.models import Lesson, LessonProgress

lessons = [
    {
        "title": "What Is Phishing?",
        "lesson_order": 1,
        "content": """
<h2>What is phishing?</h2>
<p>Phishing is when a criminal pretends to be someone you trust so you will:</p>
<ul>
    <li>give them your password or personal information</li>
    <li>click a dangerous link or open a dangerous file</li>
    <li>send them money or gift cards</li>
</ul>
<p>The name comes from "fishing." The attacker sends out bait and waits for someone to bite.</p>

<h2>Why does it matter?</h2>
<p>Most cyber attacks on companies start with one phishing email. If one employee
clicks, an attacker can steal company data, lock up computers, or steal money.
Attackers do not need to break in if someone opens the door for them.</p>

<h2>Common types of phishing</h2>
<ul>
    <li><strong>Email phishing</strong> - a fake email sent to lots of people.</li>
    <li><strong>Spear phishing</strong> - a fake email made for one person, using their name, job, or boss's name.</li>
    <li><strong>Smishing</strong> - phishing by text message.</li>
    <li><strong>Vishing</strong> - phishing by phone call (voice).</li>
</ul>

<h2>Example</h2>
<div class="example-email">
    <p><strong>From:</strong> Amazon Support &lt;<span class="red-flag">support@amaz0n-orders.net</span>&gt;</p>
    <p><strong>Subject:</strong> Your order could not be delivered</p>
    <p>Dear Customer, we could not deliver your package.
    <span class="red-flag">Click here within 24 hours</span> to confirm your address or your order will be cancelled.</p>
</div>
<p>This email uses a fake address and a deadline to rush you. You will learn how to spot these signs in the next lessons.</p>

<div class="takeaways">
    <h3>Key Takeaways</h3>
    <ul>
        <li>Phishing is a trick to get your information, clicks, or money.</li>
        <li>It can come by email, text, or phone call.</li>
        <li>One click can affect the whole company.</li>
        <li>When something feels off, slow down and check.</li>
    </ul>
</div>
""",
    },

    {
        "title": "Check the Sender",
        "lesson_order": 2,
        "content": """
<h2>The name is not the address</h2>
<p>Every email has two parts in the "From" line:</p>
<ul>
    <li>the <strong>display name</strong>, like "Linda Carter"</li>
    <li>the <strong>real email address</strong>, like linda.carter@brightsidelogistics.com</li>
</ul>
<p>Anyone can type any display name. Always look at the real address, not just the name.</p>

<h2>Look-alike addresses</h2>
<p>Attackers use addresses that look almost right. Our real company address ends in
<strong>@brightsidelogistics.com</strong>. Watch out for tricks like:</p>
<ul>
    <li>an added dash: brightside<strong>-</strong>logistics.com</li>
    <li>a different ending: brightsidelogistics<strong>.co</strong> or <strong>.net</strong></li>
    <li>swapped letters or numbers: brightsidelog<strong>1</strong>stics.com</li>
    <li>extra words: brightsidelogistics<strong>-support</strong>.com</li>
</ul>

<h2>Example</h2>
<div class="example-email">
    <p><strong>From:</strong> Linda Carter &lt;<span class="red-flag">linda.carter@brightside-logistics.co</span>&gt;</p>
    <p><strong>Subject:</strong> Are you at your desk?</p>
    <p>I need your help with something quick. Reply as soon as you see this.</p>
</div>
<p>The name looks like our CEO, but the address has a dash and ends in .co instead of .com.
This is not from our company.</p>

<div class="takeaways">
    <h3>Key Takeaways</h3>
    <ul>
        <li>Always check the real email address, not just the name.</li>
        <li>Our real addresses end in @brightsidelogistics.com.</li>
        <li>Look for extra dashes, wrong endings, and swapped letters.</li>
        <li>Be extra careful when the email seems to come from a boss or manager.</li>
    </ul>
</div>
""",
    },

    {
        "title": "Urgency, Fear, and Pressure",
        "lesson_order": 3,
        "content": """
<h2>Why attackers rush you</h2>
<p>Phishing emails try to make you act <strong>before you think</strong>. If you are
worried or in a hurry, you are less likely to notice the warning signs.</p>

<h2>Common pressure tricks</h2>
<ul>
    <li><strong>Deadlines:</strong> "Your account will be closed in 24 hours."</li>
    <li><strong>Fear:</strong> "Suspicious activity was found on your account."</li>
    <li><strong>The boss:</strong> "I need this done right now. I'm in a meeting so don't call."</li>
    <li><strong>Secrecy:</strong> "Keep this between us for now."</li>
    <li><strong>Rewards:</strong> "You won a gift card! Claim it today."</li>
</ul>

<h2>Gift card scams</h2>
<p>A common trick is an email that looks like it is from a manager asking you to buy gift
cards for a client or for employees, then send the codes back. Real managers will not ask
for this by email. Gift cards are popular with criminals because they are hard to trace.</p>

<h2>Example</h2>
<div class="example-email">
    <p><strong>From:</strong> IT Security &lt;security@brightsidelogistics-alerts.net&gt;</p>
    <p><strong>Subject:</strong> <span class="red-flag">FINAL WARNING: Account locked in 1 hour</span></p>
    <p>We detected unusual activity. <span class="red-flag">If you do not verify your account
    in the next hour, you will lose access to all company systems.</span></p>
</div>
<p>The scary subject line and short deadline are meant to make you panic and click.</p>

<div class="takeaways">
    <h3>Key Takeaways</h3>
    <ul>
        <li>Pressure and panic are warning signs, not reasons to hurry.</li>
        <li>Be careful with deadlines, threats, secrecy, and "too good to be true" prizes.</li>
        <li>Managers will not ask you to buy gift cards by email.</li>
        <li>It is always OK to take a minute and check.</li>
    </ul>
</div>
""",
    },

    {
        "title": "Links and Attachments",
        "lesson_order": 4,
        "content": """
<h2>Hover before you click</h2>
<p>The words of a link can say anything. The real website it goes to can be different.
On a computer, <strong>move your mouse over the link without clicking</strong>. The real
address will show up, usually in the bottom corner of the screen.</p>
<p>On a phone, press and hold the link to see the address instead of tapping it.</p>

<h2>Reading a link</h2>
<p>The most important part of a web address is the part right before the first single "/".</p>
<ul>
    <li>Real: https://<strong>brightsidelogistics.com</strong>/login</li>
    <li>Fake: https://brightsidelogistics.com.<strong>login-check.net</strong>/login</li>
</ul>
<p>The fake one starts with our company name, but it really goes to "login-check.net."</p>

<h2>Risky attachments</h2>
<p>Attachments can hide harmful programs. Be careful with files you were not expecting, especially:</p>
<ul>
    <li><strong>.zip</strong> files (they can hide other files inside)</li>
    <li><strong>.exe</strong> files (these are programs)</li>
    <li>Office files that ask you to <strong>"Enable Content"</strong> or <strong>"Enable Macros"</strong></li>
</ul>

<h2>QR codes</h2>
<p>A QR code is just a link you can't read. Treat a QR code in an email the same as a link,
and don't scan one from a message you weren't expecting.</p>

<h2>Example</h2>
<div class="example-email">
    <p><strong>From:</strong> Shipping Updates &lt;notice@fastfreight-tracking.biz&gt;</p>
    <p><strong>Subject:</strong> Delivery problem</p>
    <p>Please review the attached form. <span class="red-flag">Attachment: Delivery_Form.zip</span></p>
    <p>Or <span class="red-flag">track your package here</span> (real address: http://track-parcel-now.ru)</p>
</div>

<div class="takeaways">
    <h3>Key Takeaways</h3>
    <ul>
        <li>Hover over links (or press and hold on a phone) before clicking.</li>
        <li>Look at the part of the address right before the first "/".</li>
        <li>Don't open attachments you weren't expecting, especially .zip and .exe files.</li>
        <li>Never click "Enable Content" or "Enable Macros" on a file from an email.</li>
    </ul>
</div>
""",
    },

    {
        "title": "Requests for Information or Money, and What to Do",
        "lesson_order": 5,
        "content": """
<h2>Things real companies won't ask for by email</h2>
<ul>
    <li>Your <strong>password</strong> - our IT department will never ask for it.</li>
    <li><strong>MFA codes</strong> - the code sent to your phone when you log in. Never give it to anyone.</li>
    <li>Changes to <strong>bank account details</strong> for a vendor or your paycheck.</li>
    <li>Urgent <strong>wire transfers</strong> or payments outside the normal process.</li>
</ul>

<h2>Verify it a different way</h2>
<p>If an email asks for money or information, check that it is real <strong>without using
anything in the email</strong>:</p>
<ul>
    <li>Call the person at a phone number you already know (not one in the email).</li>
    <li>Walk over and ask them in person.</li>
    <li>Go to the website by typing the address yourself.</li>
</ul>

<h2>Example</h2>
<div class="example-email">
    <p><strong>From:</strong> Payroll Department &lt;payroll@brightsidelogistics.com&gt;</p>
    <p><strong>Subject:</strong> Update your direct deposit</p>
    <p><span class="red-flag">Reply with your new bank account and routing number</span>
    so your next paycheck is not delayed.</p>
</div>
<p>Even if the address looks right, an account can be hacked. A request for bank details by
email should always be checked with a phone call or in person.</p>

<h2>What to do if you see a phishing email</h2>
<ol>
    <li><strong>Don't</strong> click links, open attachments, or reply.</li>
    <li><strong>Report it</strong> to the IT department (extension 4357).</li>
    <li><strong>Delete it</strong> after you report it.</li>
</ol>

<h2>What to do if you already clicked</h2>
<p>Don't panic and don't hide it. <strong>Tell IT right away.</strong> If you typed in your
password, change it. The faster IT knows, the less damage an attacker can do. Nobody gets in
trouble for reporting quickly.</p>

<div class="takeaways">
    <h3>Key Takeaways</h3>
    <ul>
        <li>Never share your password or MFA codes with anyone.</li>
        <li>Check requests for money or bank changes with a phone call or in person.</li>
        <li>Don't click, report to IT, then delete.</li>
        <li>If you already clicked, tell IT right away.</li>
    </ul>
</div>
""",
    },
]


def seed():
    app = create_app()

    with app.app_context():
        LessonProgress.query.delete()
        Lesson.query.delete()

        for info in lessons:
            lesson = Lesson(
                title=info["title"],
                lesson_order=info["lesson_order"],
                content=info["content"],
            )
            db.session.add(lesson)

        db.session.commit()
        print(f"Added {len(lessons)} lessons to the database.")

        for info in lessons:
            print(f"  {info['lesson_order']}. {info['title']}")

if __name__ == "__main__":
    seed()
