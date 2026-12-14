# Interview practice · Hinglish

**IMAP kyun?** Inbox se messages read karne hain. SMTP ka use sending ke liye hota hai. Read-only mode aur BODY.PEEK se unread flag change nahi hota.

**Summary kaise banti hai?** Har sentence ka TF-IDF vector banta hai. In vectors ka average email ka topic represent karta hai. Sabse close do sentences original order mein dikhte hain. Isko extractive summarization bolte hain.

**Risk kya hai?** Ek unique deadline low score le sakti hai. Original email bhi check karna chahiye. Dobara run karne par duplicate send possible hai. Production mein mailbox UIDVALIDITY aur UID ke saath delivery status store kar sakte hain.

**Testing?** Mock client se check hota hai ki Twilio ko sahi number aur body mile. Real delivery alag se verify karni padegi.
