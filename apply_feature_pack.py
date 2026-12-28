"""apply_feature_pack.py - WhatsApp float, price estimator, review reply, contact page."""
from pathlib import Path
import sys
import re

ROOT = Path(r'C:\Users\kulas\OneDrive\Desktop\my_professional_site')
if not ROOT.exists():
    print(f"ERROR: {ROOT} not found")
    sys.exit(1)

print(f"Project root: {ROOT}\n")

# ═══════════════════════════════════════════════════════════════════
# 1. WhatsApp floating button + footer Contact link → base.html
# ═══════════════════════════════════════════════════════════════════
base_path = ROOT / 'templates' / 'business' / 'base.html'
base = base_path.read_text(encoding='utf-8')

WA_ICON = 'M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z'

if 'wa-float' not in base:
    wa = (
        '    {% if profile.phone_href %}\n'
        '    <a class="wa-float" href="https://wa.me/{{ profile.phone_href|cut:\'+\' }}?text=Hi%20TechErrorClear%2C%20I%27d%20like%20to%20know%20more%20about%20your%20project%20services." target="_blank" rel="noopener" aria-label="Chat on WhatsApp" title="Chat on WhatsApp">\n'
        '        <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="' + WA_ICON + '"/></svg>\n'
        '    </a>\n'
        '    {% endif %}\n'
    )
    marker = '    <div class="theme-switcher" role="group" aria-label="Theme">'
    if marker in base:
        base = base.replace(marker, wa + marker, 1)
        print("OK: inserted WhatsApp floating button in base.html")
    else:
        print("! theme-switcher marker not found - WhatsApp button not inserted")
else:
    print("OK: wa-float already present")

footer_booking = '<li><a href="{% url \'business:booking\' %}">Book a project</a></li>'
if "url 'business:contact'" not in base:
    if footer_booking in base:
        base = base.replace(
            footer_booking,
            footer_booking + '\n                    <li><a href="{% url \'business:contact\' %}">Contact</a></li>',
            1
        )
        print("OK: added Contact link to footer Explore")
    else:
        print("! footer booking link not found - Contact link not added")
else:
    print("OK: Contact footer link already present")

base_path.write_text(base, encoding='utf-8')

# ═══════════════════════════════════════════════════════════════════
# 2. Price estimator → services.html
# ═══════════════════════════════════════════════════════════════════
svc_path = ROOT / 'templates' / 'business' / 'services.html'
svc = svc_path.read_text(encoding='utf-8')

if 'estimate-card' not in svc:
    estimate_section = r'''<section class="section">
    <div class="container">
        <div class="section-head">
            <p class="eyebrow">Quick estimate</p>
            <h2 class="section-title">Estimate your project cost</h2>
            <p class="section-text">Pick a service to see the starting price. Final quote depends on scope - request a booking for an exact figure.</p>
        </div>

        <div class="estimate-card">
            <div class="estimate-controls">
                <div class="field">
                    <label for="est-service">Service</label>
                    <select id="est-service">
                        {% for service in services %}
                            <option value="{{ service.slug }}" data-price="{{ service.price }}" data-duration="{{ service.duration }}">{{ service.title }}</option>
                        {% endfor %}
                    </select>
                </div>
                <label class="estimate-check">
                    <input type="checkbox" id="est-rush">
                    <span>Rush delivery (+30%)</span>
                </label>
            </div>
            <div class="estimate-output" aria-live="polite">
                <p class="estimate-label">Estimated starting price</p>
                <p class="estimate-price" id="est-price">-</p>
                <p class="estimate-note" id="est-note"></p>
            </div>
            <div class="estimate-actions">
                <a class="btn btn-primary" id="est-cta" href="{% url 'business:booking' %}">Request a quote</a>
            </div>
        </div>
    </div>
</section>

<script>
(function () {
    var sel = document.getElementById('est-service');
    var rush = document.getElementById('est-rush');
    var priceEl = document.getElementById('est-price');
    var noteEl = document.getElementById('est-note');
    var cta = document.getElementById('est-cta');
    if (!sel || !priceEl) return;

    function numFromPrice(s) {
        var m = String(s || '').replace(/[^0-9]/g, '');
        return m ? parseInt(m, 10) : null;
    }
    function fmt(n) {
        try { return '\u20B9' + n.toLocaleString('en-IN'); } catch (e) { return '\u20B9' + n; }
    }
    function update() {
        var opt = sel.options[sel.selectedIndex];
        if (!opt) return;
        var base = numFromPrice(opt.getAttribute('data-price'));
        var dur = opt.getAttribute('data-duration') || '';
        if (base === null) {
            priceEl.textContent = 'On request';
            noteEl.textContent = 'Tell us about your project and we will send a quote.';
        } else {
            var price = base;
            if (rush && rush.checked) { price = Math.round(base * 1.3 / 100) * 100; }
            priceEl.textContent = 'From ' + fmt(price);
            var notes = [];
            if (dur) notes.push('Typical timeline: ' + dur);
            if (rush && rush.checked) notes.push('Rush delivery included.');
            notes.push('Final quote depends on scope.');
            noteEl.textContent = notes.join(' ');
        }
        cta.href = '{% url "business:booking" %}?service=' + encodeURIComponent(opt.value);
    }
    sel.addEventListener('change', update);
    if (rush) rush.addEventListener('change', update);
    update();
})();
</script>

'''
    marker = '<section class="section section--alt">'
    if marker in svc:
        svc = svc.replace(marker, estimate_section + marker, 1)
        print("OK: inserted price estimator section in services.html")
    else:
        print("! section--alt marker not found in services.html")
    svc_path.write_text(svc, encoding='utf-8')
else:
    print("OK: estimate-card already present")

# ═══════════════════════════════════════════════════════════════════
# 3. Review.reply field + ContactMessage model → models.py
# ═══════════════════════════════════════════════════════════════════
models_path = ROOT / 'business' / 'models.py'
models_src = models_path.read_text(encoding='utf-8')

if 'reply = models.TextField' not in models_src:
    patched = re.sub(
        r'(class Review\(models\.Model\):.*?)(\n    class Meta:)',
        r'\1\n    reply = models.TextField(blank=True, default="", help_text="Owner reply shown under the review on the site")\2',
        models_src,
        count=1,
        flags=re.DOTALL
    )
    if patched != models_src:
        models_src = patched
        print("OK: added reply field to Review model")
    else:
        print("! could not patch Review model - check manually")
else:
    print("OK: Review.reply already present")

if 'class ContactMessage' not in models_src:
    models_src = models_src.rstrip() + '''

class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=200, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.subject or 'message'}"
'''
    print("OK: added ContactMessage model")
else:
    print("OK: ContactMessage already present")

models_path.write_text(models_src, encoding='utf-8')

# ═══════════════════════════════════════════════════════════════════
# 4. Migration for reply + ContactMessage
# ═══════════════════════════════════════════════════════════════════
mig_dir = ROOT / 'business' / 'migrations'
mig_files = sorted([p for p in mig_dir.glob('*.py') if p.name != '__init__.py'])
max_num = 0
last_stem = None
for p in mig_files:
    m = re.match(r'^(\d+)_', p.name)
    if m:
        n = int(m.group(1))
        if n > max_num:
            max_num = n
            last_stem = p.stem

existing_text = "\n".join(p.read_text(encoding='utf-8', errors='ignore') for p in mig_files)
needs_reply_mig = "name='reply'" not in existing_text
needs_contact_mig = "name='ContactMessage'" not in existing_text

if needs_reply_mig or needs_contact_mig:
    ops = []
    if needs_reply_mig:
        ops.append("""        migrations.AddField(
            model_name='review',
            name='reply',
            field=models.TextField(blank=True, default=''),
        ),""")
    if needs_contact_mig:
        ops.append("""        migrations.CreateModel(
            name='ContactMessage',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=120)),
                ('email', models.EmailField(max_length=254)),
                ('subject', models.CharField(blank=True, max_length=200)),
                ('message', models.TextField()),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={
                'ordering': ['-created_at'],
            },
        ),""")
    dep_line = f"        ('business', '{last_stem}')," if last_stem else ""
    mig_src = (
        "from django.db import migrations, models\n\n\n"
        "class Migration(migrations.Migration):\n\n"
        "    dependencies = [\n" + (dep_line + "\n" if dep_line else "") + "    ]\n\n"
        "    operations = [\n" + "\n".join(ops) + "\n    ]\n"
    )
    new_name = f"{max_num + 1:04d}_review_reply_contact.py"
    (mig_dir / new_name).write_text(mig_src, encoding='utf-8')
    print(f"OK: wrote migration {new_name}")
else:
    print("OK: migration already exists")

# ═══════════════════════════════════════════════════════════════════
# 5. Review reply display → reviews.html
# ═══════════════════════════════════════════════════════════════════
rev_path = ROOT / 'templates' / 'business' / 'reviews.html'
rev = rev_path.read_text(encoding='utf-8')

if 'review-reply' not in rev:
    old = '<p class="review-text">{{ review.text|linebreaksbr }}</p>'
    new = (
        '<p class="review-text">{{ review.text|linebreaksbr }}</p>\n'
        '                        {% if review.reply %}\n'
        '                            <div class="review-reply">\n'
        '                                <p class="review-reply-label">{{ profile.name }} replied</p>\n'
        '                                <p class="review-reply-text">{{ review.reply|linebreaksbr }}</p>\n'
        '                            </div>\n'
        '                        {% endif %}'
    )
    if old in rev:
        rev = rev.replace(old, new, 1)
        rev_path.write_text(rev, encoding='utf-8')
        print("OK: added reply block to reviews.html")
    else:
        print("! review-text line not found in reviews.html")
else:
    print("OK: review-reply already present")

# ═══════════════════════════════════════════════════════════════════
# 6. ContactForm → forms.py
# ═══════════════════════════════════════════════════════════════════
forms_path = ROOT / 'business' / 'forms.py'
forms_src = forms_path.read_text(encoding='utf-8')

if 'class ContactForm' not in forms_src:
    if 'from .models import Booking, Review' in forms_src:
        forms_src = forms_src.replace(
            'from .models import Booking, Review',
            'from .models import Booking, ContactMessage, Review',
            1
        )
    forms_src = forms_src.rstrip() + '''


class ContactForm(forms.ModelForm):
    # Honeypot - bots fill this, humans can't see it.
    website = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'hp',
            'tabindex': '-1',
            'autocomplete': 'off',
        }),
    )

    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'subject': forms.TextInput(attrs={'placeholder': 'e.g. Question about a mini project'}),
            'message': forms.Textarea(attrs={'rows': 5, 'placeholder': 'What would you like to ask?'}),
        }
'''
    forms_path.write_text(forms_src, encoding='utf-8')
    print("OK: added ContactForm to forms.py")
else:
    print("OK: ContactForm already present")

# ═══════════════════════════════════════════════════════════════════
# 7. Notification functions → notifications.py
# ═══════════════════════════════════════════════════════════════════
notif_path = ROOT / 'business' / 'notifications.py'
notif = notif_path.read_text(encoding='utf-8')

if 'def send_contact_notification' not in notif:
    notif = notif.rstrip() + '''


def send_contact_notification(obj):
    """Email admin when a contact message comes in."""
    subject = f"[TechErrorClear] New message - {obj.name}"
    body = "\\n".join([
        "New contact message on TechErrorClear",
        "",
        f"Name:    {obj.name}",
        f"Email:   {obj.email}",
        f"Subject: {obj.subject or '(no subject)'}",
        "",
        "Message:",
        obj.message,
        "",
        "-",
        f"Open in admin: https://techerrorclear.com/admin/business/contactmessage/{obj.pk}/change/",
    ])
    return _send(subject, body)


def send_contact_ack_to_customer(obj):
    """Auto-reply to the customer when they submit a contact message."""
    if not obj.email:
        return False
    subject = "Thanks - we received your message"
    body = (
        f"Hi {obj.name},\\n\\n"
        f"Thanks for contacting TechErrorClear. We received your message and will "
        f"reply within one business day.\\n\\n"
        f"Your message:\\n{obj.message}\\n\\n"
        f"- TechErrorClear\\n"
        f"https://techerrorclear.com"
    )
    return _send_to_customer(subject, body, obj.email)
'''
    notif_path.write_text(notif, encoding='utf-8')
    print("OK: added contact notification functions")
else:
    print("OK: contact notifications already present")

# ═══════════════════════════════════════════════════════════════════
# 8. Views + imports → views.py
# ═══════════════════════════════════════════════════════════════════
views_path = ROOT / 'business' / 'views.py'
v = views_path.read_text(encoding='utf-8')

if 'from .forms import BookingForm, ReviewForm' in v:
    v = v.replace('from .forms import BookingForm, ReviewForm',
                  'from .forms import BookingForm, ContactForm, ReviewForm', 1)

if 'send_contact_notification' not in v:
    v = v.replace(
        '    send_review_ack_to_customer,\n',
        '    send_review_ack_to_customer,\n'
        '    send_contact_notification,\n'
        '    send_contact_ack_to_customer,\n',
        1
    )

if 'def contact(request):' not in v:
    v = v.rstrip() + '''


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            if form.cleaned_data.get('website'):
                return redirect('business:contact_thank_you')
            obj = form.save()
            send_contact_notification(obj)
            send_contact_ack_to_customer(obj)
            request.session['last_contact_name'] = obj.name
            return redirect('business:contact_thank_you')
    else:
        form = ContactForm()

    return render(request, 'business/contact.html', {'form': form})


def contact_thank_you(request):
    name = request.session.pop('last_contact_name', None)
    return render(request, 'business/thank-you.html', {
        'eyebrow': 'Message received',
        'page_title': 'Message received',
        'heading': f'Thanks, {name}!' if name else 'Thanks for your message!',
        'message': 'Your message has been received.',
        'detail': 'We will reply within one business day. A confirmation email is on its way to your inbox.',
        'cta_url': reverse('business:home'),
        'cta_label': 'Back to home',
        'secondary_url': reverse('business:services'),
        'secondary_label': 'See all services',
    })
'''
    print("OK: added contact views")

# add contact to search page_defs
if "('contact', 'Contact'" not in v:
    v = v.replace(
        "('project_center_villianur', 'Project center in Villianur', 'Project center services in Villianur'),",
        "('project_center_villianur', 'Project center in Villianur', 'Project center services in Villianur'),\n"
        "            ('contact', 'Contact', 'Send a message - general enquiries'),",
        1
    )

views_path.write_text(v, encoding='utf-8')
print("OK: patched views.py")

# ═══════════════════════════════════════════════════════════════════
# 9. URLs
# ═══════════════════════════════════════════════════════════════════
urls_path = ROOT / 'business' / 'urls.py'
u = urls_path.read_text(encoding='utf-8')

if "name='contact'" not in u:
    marker = "    path('booking/thank-you/', views.booking_thank_you, name='booking_thank_you'),"
    if marker in u:
        u = u.replace(
            marker,
            marker + "\n"
            "    path('contact/', views.contact, name='contact'),\n"
            "    path('contact/thank-you/', views.contact_thank_you, name='contact_thank_you'),",
            1
        )
        urls_path.write_text(u, encoding='utf-8')
        print("OK: added contact routes")
    else:
        print("! booking thank-you marker not found in urls.py")
else:
    print("OK: contact routes already present")

# ═══════════════════════════════════════════════════════════════════
# 10. contact.html
# ═══════════════════════════════════════════════════════════════════
CONTACT_TPL = r'''{% extends "business/base.html" %}
{% block title %}Contact - {{ profile.name }}{% endblock %}
{% block meta_description %}Send a message to TechErrorClear - questions about mini projects, full projects, web apps or custom work. Reply within one business day.{% endblock %}

{% block content %}

<section class="page-header">
    <div class="container">
        <p class="eyebrow">Contact</p>
        <h1 class="page-title">Send us a message</h1>
        <p class="page-text">Questions about a project, bulk enquiry or something else? Write to us and we will reply within one business day.</p>
    </div>
</section>

<section class="section">
    <div class="container split split--form">
        <div class="split-main">
            <form class="form-card" method="post" novalidate autocomplete="off">
                {% csrf_token %}

                <div class="hp-wrap" aria-hidden="true">
                    <label for="{{ form.website.id_for_label }}">Website</label>
                    {{ form.website }}
                </div>

                {% if form.non_field_errors %}
                    <div class="form-errors" role="alert">
                        {% for error in form.non_field_errors %}<p>{{ error }}</p>{% endfor %}
                    </div>
                {% endif %}

                <div class="form-grid">
                    <div class="field">
                        <label for="{{ form.name.id_for_label }}">Full name</label>
                        {{ form.name }}
                        {% if form.name.errors %}<p class="field-error">{{ form.name.errors.0 }}</p>{% endif %}
                    </div>
                    <div class="field">
                        <label for="{{ form.email.id_for_label }}">Email address</label>
                        {{ form.email }}
                        {% if form.email.errors %}<p class="field-error">{{ form.email.errors.0 }}</p>{% endif %}
                    </div>
                    <div class="field field--full">
                        <label for="{{ form.subject.id_for_label }}">Subject <span class="field-hint">(optional)</span></label>
                        {{ form.subject }}
                        {% if form.subject.errors %}<p class="field-error">{{ form.subject.errors.0 }}</p>{% endif %}
                    </div>
                    <div class="field field--full">
                        <label for="{{ form.message.id_for_label }}">Your message</label>
                        {{ form.message }}
                        {% if form.message.errors %}<p class="field-error">{{ form.message.errors.0 }}</p>{% endif %}
                    </div>
                </div>

                <div class="form-actions">
                    <button class="btn btn-primary" type="submit">Send message</button>
                    <p class="form-note">We reply within one business day.</p>
                </div>
            </form>
        </div>

        <aside class="split-aside">
            <div class="panel">
                <h3 class="panel-title">Studio details</h3>
                <ul class="info-list">
                    {% if profile.phone %}<li class="info-item"><span class="info-label">Phone</span><span class="info-value"><a href="tel:{{ profile.phone_href|default:profile.phone }}">{{ profile.phone }}</a></span></li>{% endif %}
                    {% if profile.email %}<li class="info-item"><span class="info-label">Email</span><span class="info-value"><a href="mailto:{{ profile.email }}">{{ profile.email }}</a></span></li>{% endif %}
                    {% if profile.address %}<li class="info-item"><span class="info-label">Studio</span><span class="info-value">{{ profile.address|linebreaksbr }}</span></li>{% endif %}
                    {% if profile.hours %}<li class="info-item"><span class="info-label">Hours</span><span class="info-value">{{ profile.hours|linebreaksbr }}</span></li>{% endif %}
                </ul>
            </div>

            <div class="panel panel--soft" style="margin-top:1.25rem;">
                <h3 class="panel-title">Prefer WhatsApp?</h3>
                <p style="font-size:.875rem; color:var(--muted); margin-bottom:1rem;">Send us a message directly on WhatsApp.</p>
                <a class="btn btn-primary btn-block" href="https://wa.me/{{ profile.phone_href|cut:'+' }}" target="_blank" rel="noopener">Chat on WhatsApp</a>
            </div>
        </aside>
    </div>
</section>

{% endblock %}
'''
(ROOT / 'templates' / 'business' / 'contact.html').write_text(CONTACT_TPL, encoding='utf-8')
print("OK: wrote templates/business/contact.html")

# ═══════════════════════════════════════════════════════════════════
# 11. Sitemap → add contact
# ═══════════════════════════════════════════════════════════════════
sm_path = ROOT / 'business' / 'sitemaps.py'
sm = sm_path.read_text(encoding='utf-8')

if "'business:contact'" not in sm:
    sm = sm.replace(
        "            'business:blog_list',",
        "            'business:blog_list',\n            'business:contact',",
        1
    )
    sm_path.write_text(sm, encoding='utf-8')
    print("OK: added contact to StaticViewSitemap")
else:
    print("OK: contact already in sitemap")

# ═══════════════════════════════════════════════════════════════════
# 12. Admin → register ContactMessage
# ═══════════════════════════════════════════════════════════════════
admin_path = ROOT / 'business' / 'admin.py'
adm = admin_path.read_text(encoding='utf-8')

if 'ContactMessageAdmin' not in adm:
    adm = adm.rstrip() + '''


from .models import ContactMessage


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name', 'email', 'subject', 'message')
    readonly_fields = ('created_at',)
    date_hierarchy = 'created_at'
'''
    admin_path.write_text(adm, encoding='utf-8')
    print("OK: registered ContactMessage in admin")
else:
    print("OK: ContactMessageAdmin already present")

# ═══════════════════════════════════════════════════════════════════
# 13. CSS → wa-float, estimate, review-reply
# ═══════════════════════════════════════════════════════════════════
css_path = ROOT / 'static' / 'css' / 'style.css'
css = css_path.read_text(encoding='utf-8')

if '.wa-float' not in css:
    css = css.rstrip() + r'''

/* ════════════════════════════════════════════════════════════════════
   Feature pack — WhatsApp float, price estimator, review reply
   ════════════════════════════════════════════════════════════════════ */

/* WhatsApp floating button (bottom-left, opposite theme switcher) */
.wa-float {
    position: fixed;
    left: 16px;
    bottom: 16px;
    z-index: 60;
    display: grid;
    place-items: center;
    width: 48px;
    height: 48px;
    border-radius: 50%;
    background: #25D366;
    color: #ffffff;
    box-shadow: 0 8px 22px rgba(37, 211, 102, .40), 0 2px 6px rgba(0, 0, 0, .15);
    transition: transform .15s var(--ease), box-shadow .15s var(--ease);
}
.wa-float:hover { transform: translateY(-2px); color: #ffffff; }
.wa-float svg { width: 26px; height: 26px; display: block; }
.wa-float:focus-visible { outline: 2px solid #25D366; outline-offset: 3px; }

@media (max-width: 480px) {
    .wa-float { left: 12px; bottom: 12px; width: 44px; height: 44px; }
    .wa-float svg { width: 24px; height: 24px; }
}
@media print { .wa-float { display: none; } }

/* Price estimator (services page) */
.estimate-card {
    max-width: 720px;
    margin-inline: auto;
    display: grid;
    gap: 1.25rem;
    padding: clamp(1.25rem, 3vw, 2rem);
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius-lg);
    box-shadow: var(--shadow-sm);
}
.estimate-controls {
    display: grid;
    grid-template-columns: minmax(0, 1fr) auto;
    gap: 1rem;
    align-items: end;
}
.estimate-check {
    display: inline-flex;
    align-items: center;
    gap: .5rem;
    padding-bottom: .8rem;
    font-size: .9375rem;
    color: var(--ink-soft);
    cursor: pointer;
    user-select: none;
}
.estimate-check input {
    width: 18px;
    height: 18px;
    accent-color: var(--accent);
    cursor: pointer;
}
.estimate-output {
    padding: 1.1rem 1.25rem;
    text-align: center;
    background: var(--bg);
    border: 1px dashed var(--border);
    border-radius: var(--radius);
}
.estimate-label {
    margin: 0;
    font-size: .75rem;
    font-weight: 600;
    letter-spacing: .12em;
    text-transform: uppercase;
    color: var(--muted);
}
.estimate-price {
    margin: .35rem 0 .25rem;
    font-family: var(--font-serif);
    font-size: clamp(1.6rem, 1.2rem + 1.4vw, 2.2rem);
    font-weight: 700;
    color: var(--ink);
}
.estimate-note {
    margin: 0;
    font-size: .875rem;
    color: var(--muted);
}
.estimate-actions { text-align: center; }

@media (max-width: 600px) {
    .estimate-controls { grid-template-columns: 1fr; }
    .estimate-check { padding-bottom: 0; }
}

/* Owner reply on website reviews */
.review-reply {
    margin-top: .85rem;
    padding: .75rem .9rem;
    background: var(--accent-soft);
    border-left: 3px solid var(--accent);
    border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
    font-size: .875rem;
}
.review-reply-label {
    margin: 0 0 .25rem;
    font-size: .6875rem;
    font-weight: 700;
    letter-spacing: .08em;
    text-transform: uppercase;
    color: var(--accent-strong);
}
.review-reply-text {
    margin: 0;
    color: var(--ink-soft);
    line-height: 1.55;
}
'''
    css_path.write_text(css, encoding='utf-8')
    print("OK: appended feature-pack CSS")
else:
    print("OK: feature-pack CSS already present")

# ═══════════════════════════════════════════════════════════════════
# 14. Verify
# ═══════════════════════════════════════════════════════════════════
print("\n=== VERIFY ===")
b = base_path.read_text(encoding='utf-8')
print("base: wa-float                :", 'wa-float' in b)
print("base: footer contact link     :", "url 'business:contact'" in b)
s = svc_path.read_text(encoding='utf-8')
print("services: estimate-card       :", 'estimate-card' in s)
m = models_path.read_text(encoding='utf-8')
print("models: Review.reply          :", 'reply = models.TextField' in m)
print("models: ContactMessage        :", 'class ContactMessage' in m)
migs = [p.name for p in (ROOT / 'business' / 'migrations').glob('*review_reply_contact*.py')]
print("migration: new file           :", migs)
r = rev_path.read_text(encoding='utf-8')
print("reviews.html: reply block     :", 'review-reply' in r)
f = forms_path.read_text(encoding='utf-8')
print("forms: ContactForm            :", 'class ContactForm' in f)
n = notif_path.read_text(encoding='utf-8')
print("notifications: contact fns    :", 'send_contact_notification' in n)
vv = views_path.read_text(encoding='utf-8')
print("views: contact                :", 'def contact(request):' in vv)
print("views: contact_thank_you      :", 'def contact_thank_you' in vv)
uu = urls_path.read_text(encoding='utf-8')
print("urls: contact route           :", "name='contact'" in uu)
ss = sm_path.read_text(encoding='utf-8')
print("sitemap: contact              :", "'business:contact'" in ss)
a = admin_path.read_text(encoding='utf-8')
print("admin: ContactMessageAdmin    :", 'ContactMessageAdmin' in a)
print("contact.html exists           :", (ROOT / 'templates' / 'business' / 'contact.html').exists())
c2 = css_path.read_text(encoding='utf-8')
print("css: wa-float                 :", '.wa-float' in c2)
print("css: estimate-card            :", '.estimate-card' in c2)
print("css: review-reply             :", '.review-reply' in c2)
print("\n=== DONE ===")