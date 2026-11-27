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
<p>Someone writes an email that looks like it came from a company, a coworker, or a service you
already use.</p>
<p>They are after one of four things: your password, a click on a bad link, someone to open a file,
or money. Sending these emails costs almost nothing, so they go out by the thousand and the sender
only needs one person to have a bad morning.</p>

<h2>Where it shows up</h2>
<ul>
    <li>Email, usually sent in bulk</li>
    <li>Text messages (smishing)</li>
    <li>Phone calls (vishing)</li>
</ul>
<p>Spear phishing is the same idea with some homework done first. The email mentions your manager,
your project, or the trip you posted about, because those details make it easier to believe.</p>

<h2>A quick example</h2>
<div class="example-email">
    <p><strong>From:</strong> Amazon Support &lt;<span class="red-flag">support@amaz0n-orders.net</span>&gt;</p>
    <p><strong>Subject:</strong> Your order could not be delivered</p>
    <p>Dear Customer, we could not deliver your package.
    <span class="red-flag">Click here within 24 hours</span> to confirm your address or your order will be cancelled.</p>
</div>
<p>The domain is one letter off, and you get 24 hours to act. Either detail on its own is enough
reason to stop.</p>

<div class="takeaways">
    <h3>If you remember nothing else</h3>
    <ul>
        <li>Phishing imitates a person or company you already deal with.</li>
        <li>The same trick turns up in text messages and phone calls.</li>
        <li>One wrong click is usually all it takes.</li>
        <li>Being told to act right now is your reason to wait.</li>
    </ul>
</div>
""",
    },

    {
        "title": "Reading the From Line",
        "lesson_order": 2,
        "content": """
<p>The From line shows two things at once. Only one of them means anything.</p>
<ul>
    <li><strong>Display name</strong> - whatever text the sender typed, for example "Linda Carter"</li>
    <li><strong>Address</strong> - the part inside the angle brackets, for example linda.carter@phishawareness.com</li>
</ul>
<p>The display name is free text, so anyone can type a manager's name into it. It takes a couple of
seconds and costs nothing.</p>

<h2>What a fake address looks like</h2>
<p>Our addresses end in <strong>@phishawareness.com</strong>. The fakes change one small thing:</p>
<ul>
    <li>phish<strong>-</strong>awareness.com - an extra dash</li>
    <li>phishawareness<strong>.co</strong> or .net - a different ending</li>
    <li>phish<strong>4</strong>wareness.com - a number where a letter should be</li>
    <li>phishawareness<strong>-support</strong>.com - a word added to the end</li>
</ul>

<div class="example-email">
    <p><strong>From:</strong> Linda Carter &lt;<span class="red-flag">linda.carter@phish-awareness.co</span>&gt;</p>
    <p><strong>Subject:</strong> Are you at your desk?</p>
    <p>I need your help with something quick. Reply as soon as you see this.</p>
</div>
<p>This one has a dash and ends in .co, so it came from outside the company even though the name
says Linda Carter.</p>

<div class="notice notice-info">
    <strong>Quick check:</strong> if the display name and the address disagree, trust the address.
</div>
""",
    },

    {
        "title": "Urgency Is a Trick",
        "lesson_order": 3,
        "content": """
<h2>Why the clock is always ticking</h2>
<p>A scared or rushed person skims. That is what these emails are counting on, since most of them
stop working as soon as you read slowly.</p>

<h2>The usual pressure plays</h2>
<ul>
    <li><strong>Deadlines.</strong> "Verify within 24 hours or the account closes."</li>
    <li><strong>Bad news.</strong> "We saw a login from a device we don't recognize."</li>
    <li><strong>A rushed manager.</strong> "I'm stuck in meetings. Don't call, just get it done."</li>
    <li><strong>Secrecy.</strong> "Don't mention this to anyone yet."</li>
    <li><strong>Free stuff.</strong> "You've been picked - claim it before midnight."</li>
</ul>

<h2>The gift card version</h2>
<p>This one is worth memorizing. An email appears to come from a manager who needs gift cards for a
client and promises to pay you back. You buy them, read the codes off the back, and pass the codes
along. By the time you ask about the money, the codes are spent. There is no chargeback and no way
to trace where the value went.</p>

<div class="example-email">
    <p><strong>From:</strong> IT Security &lt;security@phishawareness-alerts.net&gt;</p>
    <p><strong>Subject:</strong> <span class="red-flag">FINAL WARNING: account locked in 1 hour</span></p>
    <p>We detected unusual activity. <span class="red-flag">If you do not verify your account
    in the next hour, you will lose access to all company systems.</span></p>
</div>
<p>Look at the subject line again. It is trying to get you clicking before you have time to think
about it.</p>

<p>If a message says you have 24 hours, you almost certainly have longer than that. Call the person
or check the account through the site you normally use, and the deadline will still be waiting when
you get back.</p>
""",
    },

    {
        "title": "Links, Files, and QR Codes",
        "lesson_order": 4,
        "content": """
<h2>Hover first</h2>
<p>Link text can say anything. Where it points is set separately, so it is worth checking before you
click. On a computer, rest the pointer on the link and read the address in the bottom corner of the
window. On a phone, press and hold the link instead of tapping it.</p>

<h2>Which part of the address matters</h2>
<p>Read the part just before the first single slash.</p>
<ul>
    <li>https://<strong>phishawareness.com</strong>/login - goes to us</li>
    <li>https://phishawareness.com.<strong>login-check.net</strong>/login - goes to login-check.net</li>
</ul>
<p>In the second one, our name is sitting in front so it looks right at a glance. The address it
actually loads is login-check.net.</p>

<h2>Files you did not ask for</h2>
<p>Before you open an attachment, ask whether you were expecting it. The riskiest kinds:</p>
<ul>
    <li><strong>.zip</strong> - can carry other files inside</li>
    <li><strong>.exe</strong> - a program file, and opening one runs it</li>
    <li>Office files asking you to <strong>Enable Content</strong> or <strong>Enable Macros</strong></li>
</ul>

<div class="example-email">
    <p><strong>From:</strong> Shipping Updates &lt;notice@fastfreight-tracking.biz&gt;</p>
    <p><strong>Subject:</strong> Delivery problem</p>
    <p>Please review the attached form. <span class="red-flag">Attachment: Delivery_Form.zip</span></p>
    <p>Or <span class="red-flag">track your package here</span> (real address: http://track-parcel-now.ru)</p>
</div>

<h2>QR codes</h2>
<p>You cannot tell where a QR code points just by looking at it. If one arrives in a message you
were not expecting, leave it alone. On a phone it is also easy to lose track of which site finally
opened.</p>

<div class="takeaways">
    <h3>Three habits</h3>
    <ol>
        <li>Check a link's real destination first (hover on a computer, press and hold on a phone).</li>
        <li>Look at the part of the address just before the first slash.</li>
        <li>Leave unexpected attachments alone, particularly .zip and .exe files.</li>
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
    <li>Your password. IT will not ask for it, and nobody else who needs it should either.</li>
    <li>MFA codes. That number exists to keep other people out.</li>
    <li>New bank details for payroll or for a vendor.</li>
    <li>A wire transfer that has to skip the normal approval process.</li>
</ul>

<h2>Verify without using the email</h2>
<p>When a message asks for money or information, confirm it some other way. Dial the number you
already have on file, walk over and ask, or type the website address in yourself.</p>

<div class="example-email">
    <p><strong>From:</strong> Payroll Department &lt;payroll@phishawareness.com&gt;</p>
    <p><strong>Subject:</strong> Update your direct deposit</p>
    <p><span class="red-flag">Reply with your new bank account and routing number</span>
    so your next paycheck is not delayed.</p>
</div>
<p>The address really is ours here, which is what makes this one harder. A company mailbox can be
taken over. Payroll changes get a phone call, no exceptions.</p>

<h2>If you spot one</h2>
<ol>
    <li>Stop. No links, no attachments, no reply.</li>
    <li>Report it to IT at extension 4357.</li>
    <li>Delete it once IT has it.</li>
</ol>

<h2>If you already clicked</h2>
<p>Tell IT right away. Reporting early is expected here. Nobody is going to be annoyed with you for it.</p>

<div class="notice notice-warning">
    <strong>If you typed your password into a page you did not recognize,</strong> change it now and
    tell IT what happened.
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
