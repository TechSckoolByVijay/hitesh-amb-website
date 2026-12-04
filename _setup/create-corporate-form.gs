/**
 * Creates the "Corporate Gifting Enquiry" Google Form for Amit Misthan Bhandar
 * in YOUR Google account, linked to a Google Sheet, with email alerts for new enquiries.
 *
 * HOW TO USE (5 minutes, one time):
 *  1. Open https://script.google.com  →  "New project"
 *  2. Delete the sample code, paste this whole file, click 💾 Save
 *  3. Select the function "createCorporateForm" at the top and click ▶ Run
 *  4. Allow the permissions Google asks for (it is your own script)
 *  5. Open "Execution log": copy the PUBLIC FORM LINK
 *  6. Paste that link into js/site-config.js  →  googleFormUrl: "https://forms.gle/...."
 *
 * (This folder starts with "_" so GitHub Pages does not publish it.)
 */
function createCorporateForm() {
  var form = FormApp.create('Corporate Gifting Enquiry – Amit Misthan Bhandar (Chidawa)');
  form.setDescription(
    'Ram Ram ji! 🙏 Authentic Chidawa laddu, peda & kaju katli gift boxes for employees, clients and festivals.\n' +
    'Share your requirement and we will send options with a quotation, usually within a few hours.\n\n' +
    'Prefer to talk? WhatsApp / Call: +91 63756 35619 · +91 96940 18427 · ambsweets.com'
  );
  form.setConfirmationMessage(
    'Thank you! 🙏 We have received your enquiry and will contact you shortly with options and a quotation.\n' +
    'For urgent orders, WhatsApp us at +91 63756 35619.'
  );
  form.setCollectEmail(false);
  form.setProgressBar(true);

  // --- Section 1: Contact details
  form.addSectionHeaderItem().setTitle('Your details');
  form.addTextItem().setTitle('Your name').setRequired(true);
  var phone = form.addTextItem().setTitle('Phone / WhatsApp number').setRequired(true);
  phone.setValidation(FormApp.createTextValidation()
    .requireTextMatchesPattern('^[+0-9 \\-]{10,15}$')
    .setHelpText('Please enter a valid 10-digit mobile number').build());
  form.addTextItem().setTitle('Company name').setRequired(true);
  form.addTextItem().setTitle('Designation').setRequired(false);
  var email = form.addTextItem().setTitle('Work email').setRequired(false);
  email.setValidation(FormApp.createTextValidation().requireTextIsEmail().build());
  form.addTextItem().setTitle('Delivery city / office location').setHelpText('e.g. Gurugram Sector 44, Noida Sector 62, Delhi').setRequired(true);

  // --- Section 2: Requirement
  form.addPageBreakItem().setTitle('Your requirement');
  form.addMultipleChoiceItem().setTitle('Occasion').setRequired(true)
    .setChoiceValues(['Diwali', 'New Year', 'Holi', 'Raksha Bandhan', 'Client / dealer gifting', 'Employee celebration / onboarding', 'Wedding', 'Other'])
    .showOtherOption(false);
  form.addMultipleChoiceItem().setTitle('How many gift boxes?').setRequired(true)
    .setChoiceValues(['25 – 50', '50 – 100', '100 – 200', '200 – 500', '500+']);
  form.addMultipleChoiceItem().setTitle('Budget per box (approx.)').setRequired(true)
    .setChoiceValues(['Under ₹300', '₹300 – ₹600', '₹600 – ₹1,200', '₹1,200 – ₹2,000', '₹2,000+', 'Not sure – please suggest']);
  form.addCheckboxItem().setTitle('What would you like inside the box?')
    .setChoiceValues(['Chidawa Boondi Laddu', 'Malai Peda', 'Kesariya Peda', 'Kaju Katli', 'Besan Laddu', 'Soan Papdi', 'Milk Cake', 'Dry Fruits', 'Please suggest a mix'])
    .showOtherOption(true);
  form.addMultipleChoiceItem().setTitle('Box weight / size')
    .setChoiceValues(['250 g', '500 g', '1 kg', 'Not sure – please suggest']);
  form.addMultipleChoiceItem().setTitle('Branding')
    .setChoiceValues(['Greeting card with our message', 'Company logo sticker / card', 'Custom branded box / sleeve', 'No branding needed']);
  form.addDateItem().setTitle('Required delivery date').setRequired(true);
  form.addMultipleChoiceItem().setTitle('Delivery type')
    .setChoiceValues(['Single office address', 'Multiple addresses (we will share a list)', 'Pickup from Chidawa']);
  form.addMultipleChoiceItem().setTitle('Do you need a GST invoice?')
    .setChoiceValues(['Yes', 'No']);
  form.addParagraphTextItem().setTitle('Anything else we should know?')
    .setHelpText('Sugar-free options, special packaging, sample request, preferred call time, etc.');
  form.addMultipleChoiceItem().setTitle('Best way to reach you')
    .setChoiceValues(['WhatsApp', 'Phone call', 'Email']);

  // --- Responses go to a Google Sheet
  var ss = SpreadsheetApp.create('Corporate Enquiries – Amit Misthan Bhandar');
  form.setDestination(FormApp.DestinationType.SPREADSHEET, ss.getId());

  // --- Email alert on every new enquiry
  ScriptApp.newTrigger('notifyOwner').forForm(form).onFormSubmit().create();

  Logger.log('PUBLIC FORM LINK (paste into js/site-config.js): ' + form.getPublishedUrl());
  Logger.log('Short link: ' + form.shortenFormUrl(form.getPublishedUrl()));
  Logger.log('Edit form: ' + form.getEditUrl());
  Logger.log('Responses sheet: ' + ss.getUrl());
}

/** Sends you an email with the enquiry details whenever someone submits the form. */
function notifyOwner(e) {
  var lines = e.response.getItemResponses().map(function (r) {
    var v = r.getResponse();
    return r.getItem().getTitle() + ': ' + (Array.isArray(v) ? v.join(', ') : v);
  });
  MailApp.sendEmail({
    to: Session.getEffectiveUser().getEmail(),
    subject: '🎁 New corporate enquiry – ambsweets.com',
    body: 'New corporate gifting enquiry:\n\n' + lines.join('\n') + '\n\nReply quickly: the faster the quote, the higher the chance of winning the order!'
  });
}
