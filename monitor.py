# Importing Libraries
import tkinter as tk
from tkinter import ttk
from tkinter import *
#from PIL import Image,  ImageTk
import numpy as np
import cv2 
import smtplib 
import ssl
from email.message import EmailMessage
import mimetypes
tnk=tk.Tk()

with open("file.txt", "r") as f:
    vehicle_no = f.read().strip() or "Unknown"

#Defining Function for Programming the Camera Input and Sending the second e-mail
def video1():
    tnk.destroy()
    #Writing EMail Receivers and Senders
    email_sender = '' #Type email address of the sender 
    email_password = '' #Type the password
    email_receiver = '' #Type email address of receiver

    subject = f'Vehicle {vehicle_no} has started operations' 
    body = f"""
    Vehicle No: {vehicle_no}
    Vehicle Type: Car/Taxi

    The vehicle has started operations and the programs have started running. 
    """
    em = EmailMessage() 
    em['From'] = email_sender 
    em['To'] = email_receiver
    em['Subject'] = subject
    em.set_content(body)
    context = ssl.create_default_context()
    with smtplib.SMTP_SSL('smtp.gmail.com', 465, context=context) as smtp:
        smtp.login(email_sender, email_password)
        smtp.sendmail(email_sender, email_receiver, em.as_string())
    faceCascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml') 
    cam = cv2.VideoCapture(0)
    cam.set(3,1600) 
    cam.set(4,700) 
    while True:
        ret, img = cam.read() 
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) 
        faces = faceCascade.detectMultiScale(
            gray,     
            scaleFactor=1.2,
            minNeighbors=5,     
            minSize=(20, 20) 
        )         
        for (x,y,w,h) in faces: 
            cv2.rectangle(img,(x,y),(x+w,y+h),(0,100,255),2)
            roi_gray = gray[y:y+h, x:x+w]
            roi_color = img[y:y+h, x:x+w]
        font = cv2.FONT_HERSHEY_SIMPLEX
        j = len(faces)
        cv2.putText(img, 'DRIVER INTERFACE',(40,50), font,2,(255,0,255),4)
        cv2.putText(img, 'Number of People:'+str(j),(10,100), font,1,(0,255,255),2)
        
        if (j > 5):
            subject = f'Overloaded Vehicle {vehicle_no} Detected'
            mes=f"""
            Vehicle Status: OVERLOADED
            Vehicle Type: Car/Taxi
            Vehicle Limit: 5
            Vehicle No: {vehicle_no}
            """
            mes2='''
            Overloading the vehicle is a dangerous act posing threat for the overall health and safety of the
            passengers.
            Please take necessary actions to make sure the vehicle is not overloaded.
            '''
            body = mes+'Number of People Inside the Vehicle: ' + str(j) + mes2
            em = EmailMessage() 
            em['From'] = email_sender 
            em['To'] = email_receiver
            em['Subject'] = subject
            em.set_content(body)
            context = ssl.create_default_context()
            cv2.putText(img, 'OVERLOADED',(350,100), font,1,(0,255,255),2)
            cv2.imwrite('overloaded.jpg', img) 
            mime_type, _ = mimetypes.guess_type('overloaded.jpg')
            mime_type, mime_subtype = mime_type.split('/')
            with open('overloaded.jpg', 'rb') as file:
                em.add_attachment(file.read(), 
                maintype=mime_type,
                subtype=mime_subtype, 
                filename='overloaded.jpg')
            with smtplib.SMTP_SSL('smtp.gmail.com', 465, context=context) as smtp:
                smtp.login(email_sender, email_password)
                smtp.sendmail(email_sender, email_receiver, em.as_string())
            cam.release()
            cv2.destroyAllWindows()
            import alert
            alert.display()
            break
        else:
            cv2.putText(img, 'NOT OVERLOADED',(350,100), font,1,(0,255,255),2)
        cv2.imshow('AI Countengify: Driver Interface',img)

        k = cv2.waitKey(30) & 0xff 
        if k == 27:     
            break
    
    cam.release()
    cv2.destroyAllWindows()



#Defining Function for Programming the Camera Input and Sending the second e-mail
def video2():
    tnk.destroy()
    #Writing EMail Receivers and Senders
    email_sender = '' #Type email address of the sender 
    email_password = '' #Type the password
    email_receiver = '' #Type email address of receiver
    subject = f'Vehicle {vehicle_no} has started operations' 
    body = f"""
        Vehicle No: {vehicle_no}
        Vehicle Type: Van
    
        The vehicle has started operations and the programs have started running. 
        """
    em = EmailMessage() 
    em['From'] = email_sender 
    em['To'] = email_receiver
    em['Subject'] = subject
    em.set_content(body)
    context = ssl.create_default_context()
    with smtplib.SMTP_SSL('smtp.gmail.com', 465, context=context) as smtp:
        smtp.login(email_sender, email_password)
        smtp.sendmail(email_sender, email_receiver, em.as_string())
    faceCascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml') 
    cam = cv2.VideoCapture(0)
    cam.set(3,1600) 
    cam.set(4,700) 

    while True:
        ret, img = cam.read() 
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) 
        faces = faceCascade.detectMultiScale(
            gray,     
            scaleFactor=1.2,
            minNeighbors=5,     
            minSize=(20, 20) 
        )         
        for (x,y,w,h) in faces: 
            cv2.rectangle(img,(x,y),(x+w,y+h),(0,100,255),2)
            roi_gray = gray[y:y+h, x:x+w]
            roi_color = img[y:y+h, x:x+w]
        font = cv2.FONT_HERSHEY_SIMPLEX
        j = len(faces)
        cv2.putText(img, 'DRIVER INTERFACE',(40,50), font,2,(255,0,255),4)

        cv2.putText(img, 'Number of People:'+str(j),(10,100), font,1,(0,255,255),2)
        
        if (j > 10):
            subject = f'Overloaded Vehicle {vehicle_no} Detected'
            mes=f"""
            Vehicle Status: OVERLOADED
            Vehicle Type: Van
            Vehicle Limit: 10
            Vehicle No: {vehicle_no}
            """
            mes2='''
            Overloading the vehicle is a dangerous act posing threat for the overall health and safety of the
            passengers.
            Please take necessary actions to make sure the vehicle is not overloaded.
            '''
            body = mes+'Number of People Inside the Vehicle: ' + str(j) + mes2
            em = EmailMessage() 
            em['From'] = email_sender 
            em['To'] = email_receiver
            em['Subject'] = subject
            em.set_content(body)
            context = ssl.create_default_context()
            cv2.putText(img, 'OVERLOADED',(350,100), font,1,(0,255,255),2)
            cv2.imwrite('overloaded.jpg', img) 
            mime_type, _ = mimetypes.guess_type('overloaded.jpg')
            mime_type, mime_subtype = mime_type.split('/')
            with open('overloaded.jpg', 'rb') as file:
                em.add_attachment(file.read(), 
                maintype=mime_type,
                subtype=mime_subtype, 
                filename='overloaded.jpg')
            with smtplib.SMTP_SSL('smtp.gmail.com', 465, context=context) as smtp:
                smtp.login(email_sender, email_password)
                smtp.sendmail(email_sender, email_receiver, em.as_string())
            cam.release()
            cv2.destroyAllWindows()
            import alert
            alert.display()
            break
        else:
            cv2.putText(img, 'NOT OVERLOADED',(350,100), font,1,(0,255,255),2)
        cv2.imshow('AI Countengify: Driver Interface',img)

        k = cv2.waitKey(30) & 0xff 
        if k == 27:     
            break
    
    cam.release()
    cv2.destroyAllWindows()



#Defining Function for Programming the Camera Input and Sending the second e-mail
def video3():
    tnk.destroy()
    #Writing EMail Receivers and Senders
    email_sender = '' #Type email address of the sender 
    email_password = '' #Type the password
    email_receiver = '' #Type email address of receiver
    
    subject = f'Vehicle {vehicle_no} has started operations' 
    body = f"""
    Vehicle No: {vehicle_no}
    Vehicle Type: Bus

    The vehicle has started operations and the programs have started running. 
    """
    em = EmailMessage() 
    em['From'] = email_sender 
    em['To'] = email_receiver
    em['Subject'] = subject
    em.set_content(body)
    context = ssl.create_default_context()
    with smtplib.SMTP_SSL('smtp.gmail.com', 465, context=context) as smtp:
        smtp.login(email_sender, email_password)
        smtp.sendmail(email_sender, email_receiver, em.as_string())
    faceCascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml') 
    cam = cv2.VideoCapture(0)
    cam.set(3,1600) 
    cam.set(4,700) 
    while True:
        ret, img = cam.read() 
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) 
        faces = faceCascade.detectMultiScale(
            gray,     
            scaleFactor=1.2,
            minNeighbors=5,     
            minSize=(20, 20) 
        )         
        for (x,y,w,h) in faces: 
            cv2.rectangle(img,(x,y),(x+w,y+h),(0,100,255),2)
            roi_gray = gray[y:y+h, x:x+w]
            roi_color = img[y:y+h, x:x+w]
        font = cv2.FONT_HERSHEY_SIMPLEX
        j = len(faces)
        cv2.putText(img, 'DRIVER INTERFACE',(40,50), font,2,(255,0,255),4)
        cv2.putText(img, 'Number of People:'+str(j),(10,100), font,1,(0,255,255),2)
        if (j > 20):
            subject = f'Overloaded Vehicle {vehicle_no} Detected'
            mes=f"""
            Vehicle Status: OVERLOADED
            Vehicle Type: Bus
            Vehicle Limit: 20
            Vehicle No: {vehicle_no}
            """
            mes2='''
            Overloading the vehicle is a dangerous act posing threat for the overall health and safety of the
            passengers.
            Please take necessary actions to make sure the vehicle is not overloaded.
            '''
            body = mes+'Number of People Inside the Vehicle: ' + str(j) + mes2
            em = EmailMessage() 
            em['From'] = email_sender 
            em['To'] = email_receiver
            em['Subject'] = subject
            em.set_content(body)
            context = ssl.create_default_context()
            cv2.putText(img, 'OVERLOADED',(350,100), font,1,(0,255,255),2)
            cv2.imwrite('overloaded.jpg', img) 
            mime_type, _ = mimetypes.guess_type('overloaded.jpg')
            mime_type, mime_subtype = mime_type.split('/')
            with open('overloaded.jpg', 'rb') as file:
                em.add_attachment(file.read(), 
                maintype=mime_type,
                subtype=mime_subtype, 
                filename='overloaded.jpg')
            with smtplib.SMTP_SSL('smtp.gmail.com', 465, context=context) as smtp:
                smtp.login(email_sender, email_password)
                smtp.sendmail(email_sender, email_receiver, em.as_string())
            cam.release()
            cv2.destroyAllWindows()
            import alert
            alert.display()
            break
        else:
            cv2.putText(img, 'NOT OVERLOADED',(350,100), font,1,(0,255,255),2)
        cv2.imshow('AI Countengify: Driver Interface',img)

        k = cv2.waitKey(30) & 0xff 
        if k == 27:     
            break
    
    cam.release()
    cv2.destroyAllWindows()

#Formatting the first screen
tnk.title('AI Countengify: Count Passengers and Notify')
tnk.geometry('1000x600')
tnk.resizable (True, True)
icon=PhotoImage(file="logo.png")
tnk.iconphoto(True,icon)
bg=PhotoImage(file='intro.png')
label=Label(tnk, image=bg)
label.pack()
bg4 = PhotoImage(file='car.png')
bg2=PhotoImage(file='van.png')
bg3=PhotoImage(file='bus.png')
justify=tk.CENTER
but1= tk.Button (tnk, text='-' ,image=bg4,font='Helvetica', command=lambda: [video1()])
but1.pack()
but2= tk.Button (tnk, text='-' ,image=bg2,font='Helvetica', command=lambda: [video2()])
but2.pack()
but3= tk.Button (tnk, text='-' ,image=bg3,font='Helvetica', command=lambda: [video3()])
but3.pack()
tnk.mainloop()
