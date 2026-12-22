// Specify that the iframe that contains the current topic may access
// the full screen. This way, iframes in a topic, such as video 
// players, may also access the full screen. This hack works 
// with Flare 8 HTML5 targets and uses jQuery.

$(document).ready(function() {
  $("#topic").attr({ "allowfullscreen": "", "webkitallowfullscreen": "", "mozallowfullscreen": ""});
});