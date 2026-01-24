import tkinter as tk
import pymysql
import mysql.connector
from tkinter import messagebox
from PIL import Image, ImageTk
import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LinearRegression
root=tk.Tk()
root.title("Child trafficking")
root.geometry("1536x864")

#background image

# Load image
bg_image = Image.open("child.png")
bg_image = bg_image.resize((1536,864))
root.bg_photo = ImageTk.PhotoImage(bg_image)

# Label for background
bg_label = tk.Label(root, image=root.bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

#Login page

frame=tk.Frame(root,bg="#1E1E1E",width=400,height=400,highlightbackground="#B11226",highlightthickness=2)
frame.place(x=500,y=300)


heading=tk.Label(frame,text="Login Page",font=("Arial",20,"bold"),fg="white",bg="#1E1E1E")
heading.grid(row=0,column=1)

label=tk.Label(frame,text="User :- ",font=("Arial",16),fg="white",bg="#1E1E1E")
label.grid(row=3,column=0)
e1=tk.Entry(frame,bg="#2B2B2B",fg="white",insertbackground="white")
e1.grid(row=3,column=1)

label1=tk.Label(frame,text="Password :- ",font=("Arial",16),fg="white",bg="#1E1E1E")
label1.grid(row=4,column=0)
e2=tk.Entry(frame,show="*",bg="#2B2B2B",fg="white",insertbackground="white")
e2.grid(row=4,column=1)

#sumbit button
def sumbit():
    username=e1.get()
    password=e2.get()

    conn=mysql.connector.connect(host="localhost",user="root",password="",db="ak")
    cursor=conn.cursor()
    cursor.execute("SELECT * FROM child_trafficking WHERE User=%s AND Password=%s",(username,password))

    result=cursor.fetchone()
    conn.close()

    #First Page after login
    def after_login():
        home_page=tk.Toplevel(root)
        home_page.title("Child trafficking")
        home_page.geometry("1536x864")

        bg_ima = Image.open("stop.png")
        bg_ima = bg_ima.resize((1536,864))
        home_page.bg_pho = ImageTk.PhotoImage(bg_ima)

        bg_lab = tk.Label(home_page, image=home_page.bg_pho)
        bg_lab.place(x=0, y=0, relwidth=1, relheight=1)

        after_frame=tk.Frame(home_page,bg="#B5BDE3",height=764,width=1250) 
        after_frame.place(x=100,y=100)
        heading = tk.Label(after_frame,text="Child Trafficking – General Information",font=("Arial", 20, "bold"),bg="#B5BDE3")
        heading.pack()

        # Scrollbar
        scroll = tk.Scrollbar(after_frame)
        scroll.pack(side="right", fill="y")

        # Text widget
        text = tk.Text(after_frame,wrap="word",yscrollcommand=scroll.set,font=("Arial", 12),bg="#B5BDE3",bd=0)
        text.pack(expand=True, fill="both", padx=20, pady=10)

        scroll.config(command=text.yview)

        content = """
        What is Child Trafficking?
        Child trafficking is the illegal recruitment, transportation, transfer, or harboring of children for 
        exploitation. It is a serious violation of human rights.

        Purposes of Child Trafficking:
        • Forced labour
        • Sexual exploitation
        • Forced begging
        • Child marriage
        • Illegal adoption
        • Criminal activities

        Who is Most at Risk?
        • Children from poor families
        • Orphans and homeless children
        • Children from rural and tribal areas
        • Children with limited access to education

        Causes of Child Trafficking:
        • Poverty and unemployment
        • Lack of education
        • Migration
        • False job promises
        • Weak law enforcement

        Impact on Children:
        • Physical and mental abuse
        • Loss of education
        • Psychological trauma
        • Health issues
        • Social isolation

        Prevention:
        • Education and awareness
        • Strong law enforcement
        • Community participation
        • Child Helpline 1098
        • NGO and government support
        """

        text.insert("1.0", content)
        text.config(state="disabled")  # read-only

        anotherframe=tk.Frame(home_page,bg="#B5BDE3",height=500,width=600)
        anotherframe.place(x=900,y=100)

        bg_im = Image.open("child.png")
        bg_im = bg_im.resize((600,500))
        anotherframe.bg_ph = ImageTk.PhotoImage(bg_im)

        bg_la = tk.Label(anotherframe, image=anotherframe.bg_ph)
        bg_la.place(x=0, y=0, relwidth=1, relheight=1)
        #JHARKHAND PAGE 
        def jh_page():
            jh_user=tk.Toplevel(root)
            jh_user.title("Jharkhand Child Trafficking Analysis")
            jh_user.geometry("1536x864")

            #bg image
            bg_i = Image.open("stop.png")
            bg_i = bg_i.resize((1536,864))
            jh_user.bg_p = ImageTk.PhotoImage(bg_i)
  
            bg_l = tk.Label(jh_user, image=jh_user.bg_p)
            bg_l.place(x=0, y=0, relwidth=1, relheight=1)

            main_frame=tk.Frame(jh_user,bg="#B5BDE3")
            main_frame.pack(fill="both", expand=True)
            jh_heading = tk.Label(main_frame,text="Jharkhand :- Hub Of Child Trafficking",font=("Arial", 22,"bold"),bg="#B5BDE3")
            jh_heading.pack()

            text_frame = tk.Frame(main_frame)
            text_frame.pack(fill="both", expand=True, padx=20, pady=10)



            scroll = tk.Scrollbar(text_frame)
            scroll.pack(side="right", fill="y")
            text = tk.Text(text_frame,wrap="word",yscrollcommand=scroll.set,font=("Arial", 14),bd=0)
            text.pack(side="left", fill="both", expand=True)
            scroll.config(command=text.yview)
            text.images=[]

            def offgraph():
                Victims=[331,218,172,114,145]
                Year=[2017,2018,2019,2020,2021]

                plt.bar(Year,Victims)

                plt.xlabel("Victims")
                plt.ylabel("Year")
                plt.title("Child Trafficking cases Jharkhand")

                plt.show()

            def unoffgraph():
                Vict=[350,310,190,120,145,129,130,145,135]
                Ye=[2017,2018,2019,2020,2021,2022,2023,2024,2025]

                plt.bar(Ye,Vict)

                plt.xlabel("Victims")
                plt.ylabel("Year")
                plt.title("Child Trafficking cases Jharkhand(Analyzed)")

                plt.show()

            def predict_page():
                pre=tk.Toplevel(root)
                pre.geometry("400x400")
                pre.title("Prediction page")

                #data
                yrs=np.array([0, 1, 2, 3, 4,5,6,7,8]).reshape(-1, 1)
                vct=np.array([220,210,190,120,145,129,130,145,135])

                #model
                model=LinearRegression()
                model.fit(yrs,vct)
                    
                def finalp():
                    try:
                        yrss = int(year_entry.get())
                        if yrss <= 2025:
                            messagebox.showwarning("Invalid Input","Please enter a future year (after 2025)")
                            return

                        # Raw prediction
                        future_index = yrss - 2017
                        prediction = model.predict([[future_index]])[0]


                        # Prevent negative values
                        prediction = max(0, int(prediction))
                        result_label.config(text=f"Predicted victims in {yrss}:\nApprox {prediction}\n\n\nThe above values are predictions generated\n using a machine learning which\nis only for knowledge purpose.")
                    
                    
                        if prediction < 0:
                            messagebox.showinfo("Trend Notice","Prediction reached zero.\nThis shows a strong declining trend.")
                        
                    except ValueError:
                        messagebox.showerror("Error", "Please enter a valid numeric year")


                    


                tk.Label(pre,text="Child Trafficking Prediction",font=("Arial", 18, "bold"),bg="#E3F2FD").pack(pady=15)
                tk.Label(pre,text="Enter Future Year:",font=("Arial", 13),bg="#E3F2FD").pack()
                year_entry = tk.Entry(pre,font=("Arial", 14),justify="center")
                year_entry.pack(pady=8)
                tk.Button(pre,text="Predict",font=("Arial", 12, "bold"),bg="#1976D2",fg="white",command=finalp).pack(pady=12)
                result_label = tk.Label(pre, text="", font=("Arial", 14), bg="#E3F2FD")
                result_label.pack(pady=10)



                    
            

            bit=tk.Button(text,text="Official" ,command=offgraph,font=("Arial",20),bg="#A5C4D4")
            bit1=tk.Button(text,text="Analyzed",command=unoffgraph,font=("Arial",20),bg="#A5C4D4")
            bit2=tk.Button(text,text="Pridict",command=predict_page,font=("Arial",20),bg="#A5C4D4")
            
            
            text.insert("1.0",""" 
            Jharkhand is one of the states in India with a high number of child trafficking cases and victims. According to the official state reports of the National Crime Records
            Bureau (NCRB), from 2017 to 2021 there were a total of 981 registered victims of child trafficking from Jharkhand. These figures represent only registered cases, and 
            many more incidents are believed to go unreported.
            
            *THE FIRST CASE*
            In India, Jharkhand has consistently remained among the top five states in terms of child trafficking cases. According to *The Indian Express*, the first reported child 
            trafficking case from Jharkhand came to light in September 2011, when 13 minors (12 girls and 1 boy) were rescued by the Delhi Police with the assistance of an NGO.
            Four traffickers were arrested while transporting the children from Jharkhand to Delhi.\n\n
            CLICK THE BELOW BUTTON TO SEE THE GRAPH OF OFFICIAL DATA OF 20117-2021 :-
            """)

            text.window_create("end",window=bit)

            text.insert("end","""\n\n
            As shown in the graph above, Jharkhand has consistently recorded more than 100 victims of child trafficking every year. Although the numbers show a gradual decline,
            cases continue to be reported. Most of these cases originate from rural and tribal areas, where a lack of awareness and limited access to information make children
            more vulnerable to trafficking.
            
            Major reasons behind child trafficking in Jharkhand
            
            1.Poverty and unemployment
            2.Seasonal migration and distress migration
            3.Lack of awareness and education 
            4.High concentration of tribal and remote areas
            5.Demand for cheap child labour
            6.Weak law enforcement and delayed justice
            7.Family breakdown and social issues
            8.Natural disasters and displacement
            9.Gender discrimination
            \n\n

            CLICK THE BELOW BUTTON TO SEE THE GRAPH OF ANALYZED DATA OF 20117-2025 :-
            """)

            text.window_create("end",window=bit1)

            text.insert("end","""\n\n
            According to local newspapers and other sources, over the past nine years there have been nearly 1,700 victims of child trafficking in Jharkhand. The majority of these
            victims are female, accounting for approximately 80–85 percent of the total cases. However, it has also been reported that around 900 victims have been successfully 
            rescued during this period.\n
            """)

            text.insert("end","""\n
            IF YOU WANT TO PREDICT NUMBER OF VICTIMS IN UPCOMING YEAR CLICK ON PRIDICT BUTTON
            """)
            text.window_create("end",window=bit2)

            text.insert("end","""
            \n
            """)

            imgee=Image.open("pie.png")
            photoss=ImageTk.PhotoImage(imgee)
            text.image_create("end", image=photoss)
            text.images.append(photoss)

            text.insert("end","""\n
            AGE GROUPS OF VICTIMS

            The pie chart represents the age-wise distribution of child trafficking victims in Jharkhand. It shows that children aged 15–18 years form the largest group of victims,
            followed by those aged 10–15 years, while a significant proportion of victims are below 10 years of age. This highlights the increased vulnerability of adolescents in 
            Jharkhand to trafficking, particularly due to poverty, migration, and lack of awareness.

            """)

            imgeee=Image.open("red.png")
            imgeee.resize((600,500))
            photosss=ImageTk.PhotoImage(imgeee)
            text.image_create("end", image=photosss)
            text.images.append(photosss)

            text.insert("end","""
            Most cases of child trafficking in Jharkhand originate from West Singhbhum, followed by Garhwa and Palamu. Together, these three districts account for nearly 45 
            percent of the total child trafficking victims in the state. The high incidence in these areas is closely linked to factors such as poverty, migration, mining 
            activities, and limited access to education and child protection services. Their geographical remoteness and socio-economic vulnerabilities make children from 
            these districts particularly susceptible to trafficking networks.




            """)
            

            iimgeee=Image.open("childhelp.png")
            iimgeee.resize((600,500))
            pphotosss=ImageTk.PhotoImage(iimgeee)
            text.image_create("end", image=pphotosss)
            text.images.append(pphotosss)

            text.insert("end","""



            MEASURES TAKEN BY THE JHARKHAND GOVERNMENT TO PREVENT CHILD TRAFFIKING

            • The Jharkhand government has strengthened Anti-Human Trafficking Units (AHTUs) at the district level to improve rescue operations, investigation, and
              coordination among police and child protection agencies.
            
            • Child Protection Committees and Child Welfare Committees (CWCs) have been made active in districts to identify vulnerable children and ensure timely 
              rehabilitation and legal support.
            
            • The state actively promotes and supports the Child Helpline 1098, enabling quick reporting of trafficking cases and immediate assistance to children in 
              distress.
            
            • Special emphasis is placed on awareness campaigns in tribal and rural areas, educating families about trafficking risks, safe migration, and false job offers.
            
            • Jharkhand implements central schemes such as Ujjawala and Child Protection Services (CPS) to provide rescue, shelter, education, and rehabilitation to 
              trafficking survivors.
            
            • The government collaborates with **NGOs and civil society organizations** for community vigilance, rehabilitation of rescued children, and reintegration into
              education and society.





              RECENT CASES - CHILD TRAFFICKING

            """)

            iimmgeee=Image.open("dhruvakids.png")
            iimmgeee.resize((600,500))
            pphhotosss=ImageTk.PhotoImage(iimmgeee)
            text.image_create("end", image=pphhotosss)
            text.images.append(pphhotosss)

            text.insert("end","""
            Missing Dhurwa Kids Rescued from Ramgarh
            Two minor siblings from the Dhurwa area of Ranchi went missing on January 2, 2026, after stepping out of their home to buy groceries. When they did not return, their 
            family reported the incident to the police.The disappearance led to widespread concern, protests, and torchlight marches by local residents demanding urgent action.
            After an intensive search lasting 12–13 days, Jharkhand Police rescued the children from the Chitarpur area of Ramgarh. A Special Investigation Team (SIT) was formed
            to trace the children across districts.Police arrested one man and one woman in connection with the abduction. Authorities suspect links to an organized kidnapping or
            trafficking network, and further investigation is ongoing. Jharkhand Chief Minister Hemant Soren appreciated the police effort and assured strict action against those
            involved.The children were medically examined and safely reunited with their family. A local youth who assisted in locating them was later honored by authorities.



            
            27 Minors Trafficked To Nepal

            """)

            iimmggeee=Image.open("ws.png")
            iimmggeee.resize((600,500))
            p=ImageTk.PhotoImage(iimmggeee)
            text.image_create("end", image=p)
            text.images.append(p)

            text.insert("end","""

            
            According to the Tripura Chronicles Police in Jharkhand’s West Singhbhum district have begun an investigation following allegations that 27 minors were trafficked to 
            Nepal on the pretext of providing them with better education and life opportunities, a police officer said.

            It was also alleged that attempts were made to convert the children to another religion.

            The incident came to light after two of the 27 children managed to escape from the traffickers and later narrated their ordeal to their parents after returning home.

            Superintendent of Police Amit Renu told PTI that during the investigation, a police team visited the village of the two children and found that 11 children from that 
            village had been lured and taken to Nepal.

            Out of these 11 children, four have returned, while five are still in Nepal. The district administration is taking all necessary steps to bring the remaining children
            back, the SP said.

            The police also received information about 16 other children from different parts of the district allegedly being taken in a similar manner, though no formal complaint
            has been filed yet.
            A case has been registered in connection with the alleged trafficking, and further investigation is ongoing. Police have not disclosed additional details at this stage.






            """)
            text.config(state="disabled")




        tk.Label(home_page,text="For Jharkhand Child Trafficking Analysis , ",bg="#B5BDE3",font=("Arial",20)).place(x=100,y=650)
        jh_button=tk.Button(home_page,text="Click Here",font=("Arial",15),command=jh_page)
        jh_button.place(x=630,y=650)

    if result:
        messagebox.showinfo("login","Login Successful")
        after_login()
    else:
        messagebox.showinfo("login","invalid details")

btn2=tk.Button(frame,text="Sumbit",command=sumbit,bg="#B11226",fg="white",font=("Arial",12,"bold"),activebackground="#E63946").grid(row=6,column=0)

#Quit button
btn3=tk.Button(frame,text="Quit",command=root.destroy,bg="#555555",fg="white",font=("Arial",12,"bold")).grid(row=6,column=1)

#signup button

def new_user():
    second=tk.Toplevel(root)
    second.title("Signup Page")
    second.geometry("1536x864")

    # Load image
    bg_imag = Image.open("child.png")
    bg_imag = bg_imag.resize((1536,864))
    second.bg_phot = ImageTk.PhotoImage(bg_imag)

    # Label for background
    bg_labe = tk.Label(second, image=second.bg_phot)
    bg_labe.place(x=0, y=0, relwidth=1, relheight=1)

    second_frame=tk.Frame(second,bg="#1E1E1E",width=400,height=420,highlightbackground="#B11226",highlightthickness=2)
    second_frame.place(x=500,y=300)
    
    #sign up form
    tk.Label(second_frame,text="SIGN UP",font=("Arial",20,"bold"),fg="white",bg="#1E1E1E").grid(row=0,column=1)
    tk.Label(second_frame,text="Name/User :- ",font=("Arial",16),fg="white",bg="#1E1E1E").grid(row=1,column=0)
    en1=tk.Entry(second_frame,bg="#2B2B2B",fg="white",insertbackground="white")
    en1.grid(row=1,column=1)

    tk.Label(second_frame,text="Email :-  ",font=("Arial",16),fg="white",bg="#1E1E1E").grid(row=2,column=0)
    en2=tk.Entry(second_frame,bg="#2B2B2B",fg="white",insertbackground="white")
    en2.grid(row=2,column=1)

    gender=tk.StringVar()
    gender.set("Male")

    tk.Label(second_frame,text="Gender :- ",font=("Arial",16),fg="white",bg="#1E1E1E").grid(row=3,column=0)

    tk.Radiobutton(second_frame,text="Male",variable=gender,value="Male",bg="#1E1E1E",fg="white",selectcolor="#1E1E1E").grid(row=3,column=1)
    tk.Radiobutton(second_frame,text="Female",variable=gender,value="Female",bg="#1E1E1E",fg="white",selectcolor="#1E1E1E").grid(row=3,column=2)
    tk.Radiobutton(second_frame,text="others",variable=gender,value="others",bg="#1E1E1E",fg="white",selectcolor="#1E1E1E").grid(row=3,column=3)

    age=tk.StringVar()
    age.set("18-")

    tk.Label(second_frame,text="Age :- ",font=("Arial",16),fg="white",bg="#1E1E1E").grid(row=4,column=0)

    tk.Radiobutton(second_frame,text="18 above",variable=age,value="18+",bg="#1E1E1E",fg="white",selectcolor="#1E1E1E").grid(row=4,column=1)
    tk.Radiobutton(second_frame,text="less than 18",variable=age,value="18-",bg="#1E1E1E",fg="white",selectcolor="#1E1E1E").grid(row=4,column=2)

    tk.Label(second_frame,text="City :-  ",font=("Arial",16),fg="white",bg="#1E1E1E").grid(row=5,column=0)
    en3=tk.Entry(second_frame,bg="#2B2B2B",fg="white",insertbackground="white")
    en3.grid(row=5,column=1)

    tk.Label(second_frame,text="Password :-  ",font=("Arial",16),fg="white",bg="#1E1E1E").grid(row=6,column=0)
    en4=tk.Entry(second_frame,show="*",bg="#2B2B2B",fg="white",insertbackground="white")
    en4.grid(row=6,column=1)

    def sub():
        User=en1.get()
        Email=en2.get()
        Gender=gender.get()
        Age=age.get()
        City=en3.get()
        Password=en4.get()

        if Age=="18-":
            messagebox.showwarning("warning","Minor,Access denied")
            second.destroy()
        elif User=="" or Email=="" or City=="" or Password=="":
            messagebox.showinfo("warning","Fill all the details")
        else:
            mycon=pymysql.connect(host="localhost",user="root",password="",db="ak")
            mycur = mycon.cursor()
            mycur.execute("insert into child_trafficking(User,Email,Gender,Age,City,Password) values('"+User+"','"+Email+"','"+Gender+"','"+Age+"','"+City+"','"+Password+"')")
            mycon.commit()
            mycon.close()

            if(mycon):
                print("connection succefull")
                messagebox.showinfo("Signup","Signup success,Please login")
            else:
                print("connection unsuccefull")

    
    sumbit_button=tk.Button(second_frame,text="Sumbit",command=sub,bg="#B11226",fg="white",font=("Arial",12,"bold"),activebackground="#E63946").grid(row=7,column=0)
    quit_button=tk.Button(second_frame,text="Quit",command=second.destroy,bg="#555555",fg="white",font=("Arial",12,"bold")).grid(row=7,column=1)


    

btn4=tk.Button(frame,text="New/Sign up",command=new_user,bg="#444444",fg="white",font=("Arial",12,"bold")).grid(row=6,column=2)


root.mainloop()
