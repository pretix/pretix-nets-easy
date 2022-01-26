/*global $, gettext, Dibs */
'use strict';

$(function () {
    const checkoutOptions = {
        checkoutKey: $.trim($("#nets_easy_checkout_key").html()),
        paymentId: $.trim($("#nets_easy_pid").html()),
        containerId: "paymentcontainer",
    };
    const checkout = new Dibs.Checkout(checkoutOptions);
    checkout.on('payment-completed', function (response) {
        waitingDialog.show(gettext("Processing payment…"));
        $("#paymentcontainer form").get(0).submit();
    });
});