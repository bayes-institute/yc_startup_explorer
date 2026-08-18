# App

**URL:** https://www.getdailyagape.com/app
**Description:** Download Agapé now to connect with your partner!

---

## Download Agapé - The new way to say, "I love you."

[ah-gah-pay / Greek]
Unconditional love.
Terms of Use
Privacy

function getParam(name) { name = name.replace(/[\[]/, "\\[").replace(/[\]]/, "\\]"); var regex = new RegExp("[\\?&]" + name + "=([^&#]*)"), results = regex.exec(location.search); return results === null ? "" : decodeURIComponent(results[1].replace(/\+/g, " ")); }
Webflow.push(function() {

  // Auto-populate form fields (text fields only) based on query string
  // For non-text fields like dropdown/radio/checkbox, please contact me for custom development (http://webflowexpert.com)
  $('input:text, input[type=email]').each(function() {
    var paramValue = getParam(this.id);
    if(this.value == "" && paramValue != "") this.value = paramValue;
  });

});

$(document).ready(function() {
    $(document).on('click', '[data-gatrack]', function(e) {
      var $link = $(this);
      var trackData = $link.data('gatrack');
      if (!trackData) { return; }
    
      var trackParams = [].concat(trackData.split(','));
      var eventName = trackParams[trackParams.length - 1];
        gtag('event', 'view_item', {
          'event_label': eventName,
          'event_category': 'FAQ'});
       console.log('event', 'view_item', {
          'event_label': eventName,
          'event_category': 'FAQ'});
      fbq('trackCustom', 'view_item', {
          'event_label': eventName,
          'event_category': 'FAQ'});
      });
  });
