import qrcode
#taking upi id as an input
upi_id = input("Enter your UPI ID: ") #this will help in generating the upi qr code
"""
this is format of payment url
upi://pay?pa=UPI_ID&apn=NAME&am=Amount&cu=CURRENCY&tn=MESSAGE
now the above parameters are:
pa = payee address (UPI ID onto which we are going to pay)
apn = app name (optional)(recipent name)
am = amount (optional)
cu = currency (optional, default is INR)
tn = transaction note (optional)
"""
#upi://pay?pa=UPI_ID&apn=NAME&am=Amount&cu=CURRENCY&tn=MESSAGE
#Defining the payment url based on the upi id and the payment app
#we can modify these urls based on the payment apps we want to support

phonepe_url = f"upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234"
paytm_url = f"upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234"
google_pay_url = f"upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234"
"""
what we have done her is we have created 3 different payment urls for 3 different payment apps
    now we will generate qr codes for each of these urls
    we have used f string formatting which is a type of string formatting used in python
    we have ambit variable into the string directly using {}
    mc parameter is merchant code which is optional is also used here
"""
#creating qr codes for each payment apps
phonepe_qr = qrcode.make(phonepe_url)
paytm_qr = qrcode.make(paytm_url)
google_pay_qr = qrcode.make(google_pay_url)

#saving the qr codes as images
phonepe_qr.save("phonepe_qr.png")
paytm_qr.save("paytm_qr.png")
google_pay_qr.save("google_pay_qr.png")

#displaying the qr codes (pillow lib must be installed)
phonepe_qr.show()
paytm_qr.show()
google_pay_qr.show()

