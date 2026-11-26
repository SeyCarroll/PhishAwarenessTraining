import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import create_app, db
from app.models import Lesson, LessonProgress

# the html for each lesson lives with the row and is rendered as-is
lessons = [
    {
        "title": "What Phishing Actually Is",
        "lesson_order": 1,
        "content": """
<h2>Phishing, in plain terms</h2>
<p>Somebody writes an email that pretends to come from a company, a coworker, or a service you
already use. The goal is narrow: get you to hand over a password, click a bad link, open a file,
or send money.</p>
<p>These emails cost almost nothing to send. The attacker only needs one person having a bad five
minutes.</p>

<h2>Where it shows up</h2>
<ul>
    <li>Email, usually in bulk</li>
    <li>Text messages, which people call smishing</li>
    <li>Phone calls, which people call vishing</li>
</ul>
<p>Spear phishing is the same trick aimed at one person, loaded with details that person would
recognize: their manager's name, their project, their travel schedule.</p>

<h2>A quick example</h2>
<div class="example-email">
    <p><strong>From:</strong> Amazon Support &lt;<span class="red-flag">support@amaz0n-orders.net</span>&gt;</p>
    <p><strong>Subject:</strong> Your order could not be delivered</p>
    <p>Dear Customer, we could not deliver your package.
    <span class="red-flag">Click here within 24 hours</span> to confirm your address or your order will be cancelled.</p>
</div>
<p>Two things are doing the work here: a domain that is almost right, and a countdown.</p>

<div class="takeaways">
    <h3>The short version</h3>
    <ul>
        <li>Phishing is a lie dressed up as a normal message.</li>
        <li>Email is the usual route, but texts and calls count too.</li>
        <li>One click is often all it takes.</li>
        <li>Feeling rushed is a clue, not a reason to hurry.</li>
    </ul>
</div>
""",
    },

    {
        "title": "Reading the From Line",
        "lesson_order": 2,
        "content": """
<p>The From line shows two different things at once, and only one of them is worth trusting.</p>
<ul>
    <li><strong>Display name</strong> - whatever text the sender typed, for example "Linda Carter"</li>
    <li><strong>Address</strong> - the part inside the angle brackets, for example linda.carter@phishawareness.com</li>
</ul>
<p>The display name is free text. Anyone can put a manager's name there in about four seconds.</p>

<h2>What a fake address looks like</h2>
<p>Our own addresses end in <strong>@phishawareness.com</strong>. Small changes are the whole
trick:</p>
<ul>
    <li>phish<strong>-</strong>awareness.com - an extra dash</li>
    <li>phishawareness<strong>.co</strong> or .net - a different ending</li>
    <li>phish<strong>4</strong>wareness.com - a number where a letter should be</li>
    <li>phishawareness<strong>-support</strong>.com - a word bolted on the end</li>
</ul>

<div class="example-email">
    <p><strong>From:</strong> Linda Carter &lt;<span class="red-flag">linda.carter@phish-awareness.co</span>&gt;</p>
    <p><strong>Subject:</strong> Are you at your desk?</p>
    <p>I need your help with something quick. Reply as soon as you see this.</p>
</div>
<p>Read the address, not the name. This one has a dash and stops at .co, so it did not come from
inside the company.</p>

<div class="notice notice-info">
    <strong>Rule of thumb:</strong> if the display name says boss and the address says somewhere
    else, believe the address.
</div>
""",
    },

    {
        "title": "Urgency Is a Trick",
        "lesson_order": 3,
        "content": """
<h2>Why the clock is always ticking</h2>
<p>A frightened person skims. Skimming is exactly what the attacker needs, because most of these
emails fall apart the moment you read them slowly.</p>

<h2>The usual pressure plays</h2>
<ul>
    <li><strong>A deadline.</strong> Your account closes in 24 hours.</li>
    <li><strong>A scare.</strong> We found suspicious activity on your login.</li>
    <li><strong>A boss in a hurry.</strong> I'm in meetings, don't call, just do it.</li>
    <li><strong>A secret.</strong> Keep this between us for now.</li>
    <li><strong>A prize.</strong> You have been selected, claim it today.</li>
</ul>

<h2>The gift card version</h2>
<p>This one is worth knowing by heart. An email appears to be from a manager who needs gift cards
for a client and will pay you back. You buy them, read the codes off the back, and send them along.
The codes are spent within minutes and the money is gone. Criminals like gift cards because there
is no chargeback and no way to trace where the value ended up.</p>

<div class="example-email">
    <p><strong>From:</strong> IT Security &lt;security@phishawareness-alerts.net&gt;</p>
    <p><strong>Subject:</strong> <span class="red-flag">FINAL WARNING: account locked in 1 hour</span></p>
    <p>We detected unusual activity. <span class="red-flag">If you do not verify your account
    in the next hour, you will lose access to all company systems.</span></p>
</div>
<p>Notice what the subject line is doing. It is not asking you to think. It is trying to startle
you into clicking before you get the chance to.</p>

<p>A deadline written inside an email is not a deadline. Real deadlines survive a phone call.</p>
""",
    },

    {
        "title": "Links, Files, and QR Codes",
        "lesson_order": 4,
        "content": """
<h2>Hover first</h2>
<p>Link text can say anything. Where it goes is decided separately, so check before you commit. On
a computer, rest the pointer on the link and read the address that shows up in the corner of the
window. On a phone, press and hold instead of tapping.</p>

<h2>Which part of the address matters</h2>
<p>The part to read is the bit just before the first single slash.</p>
<ul>
    <li>https://<strong>phishawareness.com</strong>/login - goes to us</li>
    <li>https://phishawareness.com.<strong>login-check.net</strong>/login - goes to login-check.net</li>
</ul>
<p>The second one is built to be skimmed. Everything in front of login-check.net is decoration.</p>

<h2>Files you did not ask for</h2>
<p>Ask yourself one question before opening an attachment: was I expecting this? The riskiest
kinds:</p>
<ul>
    <li><strong>.zip</strong> - can carry other files inside</li>
    <li><strong>.exe</strong> - a program, not a document</li>
    <li>Office files demanding <strong>Enable Content</strong> or <strong>Enable Macros</strong></li>
</ul>

<div class="example-email">
    <p><strong>From:</strong> Shipping Updates &lt;notice@fastfreight-tracking.biz&gt;</p>
    <p><strong>Subject:</strong> Delivery problem</p>
    <p>Please review the attached form. <span class="red-flag">Attachment: Delivery_Form.zip</span></p>
    <p>Or <span class="red-flag">track your package here</span> (real address: http://track-parcel-now.ru)</p>
</div>

<h2>QR codes</h2>
<p>A QR code is a link you cannot read. Same rules apply, and a code printed in an email you were
not expecting is a bad bet.</p>

<div class="takeaways">
    <h3>Three habits</h3>
    <ol>
        <li>Hover, or press and hold, before clicking.</li>
        <li>Read the address right before the first slash.</li>
        <li>Skip unexpected attachments, especially .zip and .exe.</li>
    </ol>
</div>
""",
    },

    {
        "title": "Money, Passwords, and What to Do After",
        "lesson_order": 5,
        "content": """
<h2>Things that never arrive by email</h2>
<ul>
    <li>Your password. IT will not ask, and neither will anyone else who needs it.</li>
    <li>MFA codes. That six digit number exists to keep other people out.</li>
    <li>New bank details for payroll or for a vendor.</li>
    <li>A wire transfer that has to skip the normal approval process.</li>
</ul>

<h2>Verify without using the email</h2>
<p>If a message wants money or information, confirm it through a channel the message cannot
control. Dial the number you already have on file, walk over and ask, or type the website address
into the browser yourself.</p>

<div class="example-email">
    <p><strong>From:</strong> Payroll Department &lt;payroll@phishawareness.com&gt;</p>
    <p><strong>Subject:</strong> Update your direct deposit</p>
    <p><span class="red-flag">Reply with your new bank account and routing number</span>
    so your next paycheck is not delayed.</p>
</div>
<p>Here the address really is ours, which is the point. A company mailbox can be taken over. A
payroll change is a phone call, every time.</p>

<h2>If you spot one</h2>
<ol>
    <li>Stop. No links, no attachments, no reply.</li>
    <li>Report it to IT at extension 4357.</li>
    <li>Delete it once IT has it.</li>
</ol>

<h2>If you already clicked</h2>
<p>Say so immediately. IT can reset a password in a minute. A week of silence is what turns a
mistake into an incident. Reporting early is the expected behavior, not a confession.</p>

<div class="notice notice-warning">
    <strong>Same goes for typing your password into a page you do not recognize:</strong> change it
    right away and tell IT what happened.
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
