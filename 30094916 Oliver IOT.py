from tkinter import *
from PIL import Image ,ImageTk
import csv
import random
# This COde Requires Pillow To run Properly 
# To install Pillow: Open the consol with CTRL + ` then type pip instal pillow

# Main Class all of my code runs from
class Display():
    def __init__(self):
        # Sets up the GUI
        self.root = Tk()
        self.root.title("Intelligent Whare")
        self.root.geometry("600x400+550+550")
        self.root.configure(bg="black")

        # A Defualt set of configs for widgits that can be altered later
        self.defaults = ["#000000","#ffffff",("Times New Roman", 25),RAISED,("Times New Roman", 15),("Times New Roman", 10)]
        # Copy paste for the defualt self.defualts list for easy access
        # self.frame,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[4],relief=self.defaults[3],

        # This is all of the variables that need to be set now and changed later
        # String Vars used to store and write to file
        username = StringVar()
        password = StringVar()
        password_confirm = StringVar()
        email = StringVar()
        self.inputs = [username,password,password_confirm,email]
        # List With Functions for Login Page
        self.func = [self.home_page,self.account]
        # Text Index Used on Login Page
        self.sub_text = 0
        # Lists Used for Device PAges
        self.rgb_2 = []
        self.temp = []
        # Defualt Number Of Devices
        lights_con = 10
        rooms = 5
        cam_num = 7
        plug_num = 15
        # Used For Switching bettewwn black and white Images
        self.color = ["image","image_black"]
        self.color_index = 0
        # Defualt background Color
        self.color_hex = "#000000"
        #Color List Used on Devices Page
        self.color_2 = []
        # Used FOr Writing To file
        self.user_ex = ""
        # List of Possible Rooms 
        self.rooms = ["Master Bedroom","BedRoom 2","Bedroom 3","Kitchen","Lounge","Garage","Washing Room","Dinning Room","Attic","Basement"]
        # Functions Dictonary
        self.pages = {
            0:self.account,
            1:self.account,
            2:self.home_page,
            3:self.menu,
            4:self.change_page,
            5:self.device_page,
            6:self.edit,
            7:self.add,
            }
        # Dictonary that has all the imagesand their relevent information
        self.icons = {
            1:
            {"image":Image.open("Images/lightbulb.png"),
             "image_black":Image.open("Images/lightbulb_black.png"),
             "title":"Light",
             "text":"Adjust any of the conected lights in your house",
             "device_num":lights_con},
            2:
            {"image":Image.open("Images/thermostat.png"),
             "image_black":Image.open("Images/thermostat_black.png"),
             "title":"Thermostat",
             "text":"Change the Temprature in any room in your Whare",
             "device_num":rooms},
            3:
            {"image":Image.open("Images/videocam.png"),
             "image_black":Image.open("Images/videocam_black.png"),
             "title":"Security Camera",
             "text":"View any of the Security Cameras in your house and Adjust thier Angle of Veiw",
             "device_num":cam_num},
            4:
            {"image":Image.open("Images/outlet.png"),
             "image_black":Image.open("Images/outlet_black.png"),
             "title":"Smart Plug",
             "text":"Ennable or Disable any of the Smart Plugs in your house",
             "device_num":plug_num},
            5:
            {"image":Image.open("Images/toggle_on.png"),
            "image_black":Image.open("Images/toggle_on_black.png"),},
            6:
            {"image":Image.open("Images/toggle_off.png"),
            "image_black":Image.open("Images/toggle_off_black.png"),},
            7:
            {"image":Image.open("Images/settings.png"),
            "image_black":Image.open("Images/settings_black.png"),},
            8:
            {"image":Image.open("Images/arrow_back.png"),
            "image_black":Image.open("Images/arrow_back_black.png"),},
            9:
            {"image":Image.open("Images/add.png"),
            "image_black":Image.open("Images/add_black.png"),},
            }
        # Sets the Power Toggle Of all devices to On by Defualt
        lights = []
        thermostat = []
        camera = []
        plug = []
        self.power_mode = [lights,thermostat,camera,plug]
        for i in range(4):
            for x in range(self.icons[i+1]["device_num"]):
                self.power_mode[i].append(0)
        
        # Sets the Defualt Color For the Lights Page to Black
        for x in range(self.icons[1]["device_num"]):
            self.color_2.append("#ffffff")

        # Resticts the user from changing the width
        self.root.resizable(width=False, height=False)
        # Starts Page One 
        self.set_names()
        self.pages[0](0)
        self.root.mainloop()
    
    # This Function Destroys the Frame if it exsists and then creates a new one plus asigns the column weights (width of columns)
    def frame_c(self):
        try:
            self.frame.destroy()
        except:
            pass
        self.frame = Frame(self.root,bg=self.defaults[0])
        self.frame.pack(expand=1,fill=BOTH)
        self.frame.columnconfigure(1,weight=1)
        self.frame.columnconfigure(2,weight=2)
        self.frame.columnconfigure(3,weight=1)

    # This Function runs when creating a new account and checks if the user exsists already, if the paswords match and if the email already exsists
    def check(self,index):
        if index == 1:
            # Retrives data from entery boxs
            username = self.inputs[0].get()
            password = self.inputs[1].get()
            password_2 = self.inputs[2].get()
            email = self.inputs[3].get()

            if password != password_2:
                self.sub_text = 2
                self.account(1)
                return

            # Opens the CSV File and runs through all rows to check if the username already exsists
            with open("Files/Accounts.csv","r") as file:
                reader = csv.reader(file)
                for row in reader:
                    username_saved, password_saved, password_2_saved, email_saved = row
                    
                    if username == username_saved:
                        self.sub_text = 4
                        self.func[1](1)
                        return
                    
            # Writes the new user into the CSV File once all checks have been completed
            with open("Files/Accounts.csv", "a", newline='') as file:
                writer = csv.writer(file)  
                writer.writerow([username, password, password_2, email])

            # Calls relevent page
            self.sub_text = 0
            self.func[1](0)
        
        # This Part checks when the user is loging in to see if the user exsists and if the password is correct
        else:
            username = self.inputs[0].get()
            password = self.inputs[1].get()
            with open("Files/Accounts.csv","r") as file:
                reader = csv.reader(file)
                for row in reader:
                    username_saved, password_saved, password_2_saved, email_saved = row

                    if username == username_saved and password == password_saved:
                        self.username = username
                        self.password = password
                        self.home_page(2)
                        break
                    else:
                        self.inputs[0].set("")
                        self.inputs[1].set("")
                        self.sub_text = 3
                        self.func[1](0)

    # This Function loads the 3 buttons in top left corrner, the back button, the settings button and the toggle light mode / dark mode button
    def settings(self,index,set,back_btn,add):
        # Loads all images into a list
        tk_image = []
        for x in range(5):
            image = self.icons[x+5][self.color[self.color_index]].resize((30,30))
            tk_image.append(ImageTk.PhotoImage(image))

        menu_frame = Frame(self.frame,bg=self.defaults[0])
        menu_frame.grid(row=0,column=1,padx=(10,0),pady=(5,0),sticky=NW)

        # Settings button is not loaded when in the settings menu
        if set == True:
            setting = Button(menu_frame,bg=self.defaults[0],image=tk_image[2],command= lambda:self.menu(3))
            setting.grid(row=0,column=1)
            setting.image = tk_image[2]

        # Toggle dark mode btn
        toggle = Button(menu_frame,bg=self.defaults[0],image=tk_image[self.color_index],command= lambda:self.switch(index))
        toggle.grid(row=0,column=2)
        toggle.image = tk_image[self.color_index]

        if back_btn == True:
            # Back button
            back = Button(menu_frame,bg=self.defaults[0],image=tk_image[3],command= lambda: self.back(index))
            back.grid(row=0,column=0)
            back.image = tk_image[3]

        # The Add BTN Is only called on one page But  I Decided To put it In this Function For simplicitys sake
        # This BTN Calls the add_device() Function
        if add == True:
            add_btn = Button(menu_frame,bg=self.defaults[0],image=tk_image[4],command= lambda:self.add(self.btn_clicked+10))
            add_btn.grid(row=0,column=3)
            add_btn.image = tk_image[4]

    # Function calls back, Skips the create new account screen
    def back(self,index):
        # Runs Checks To determine How to handle Page 
        if index == 2:
            self.pages[0](index-2)
            return
        elif index == 5:
            index = 3
            self.pages[index-1](index-1)
            return
        elif 5 < index < 10:
            self.pages[5](index-5)
            return
        elif index > 10:
            self.pages[5](index-10)
            return
        self.pages[index-1](index-1)

    # This Function switchs the background color when the switch button is clicked
    def switch(self,index):
        if self.defaults[0] == "#000000":
            self.defaults[0] = "#ffffff"
            self.defaults[1] = "#000000"
            self.color_index = 1
        else:
            self.defaults[0] = "#000000"
            self.defaults[1] = "#ffffff"
            self.color_index = 0

        if index == 4:
            var = self.page_u
            self.pages[index](index,var)
            return
        elif index == 5:
            var = self.btn_clicked
        elif 5 < index < 10:
            var = index - 5
            self.pages[6](var,self.btn_clicked,index-5)
            return
        elif index > 10:
            self.pages[7](index)
            return
        else:
            var = index
        self.pages[index](var)

    # This function Updates the color of the preview box when the sliders are moved
    def update(self):
        rgb_list = []
        for x in range(3):
            rgb_list.append(self.rgb[x].get())
        self.color_hex = '#%02x%02x%02x' % (rgb_list[0], rgb_list[1], rgb_list[2])
        self.color_box.config(bg=self.color_hex)
    
    # This Function sets the background color in the defualts list to the preview color
    def change_color(self,index):
        self.defaults[0] = self.color_hex
        self.menu(index)

    # This function is very complex but it runs the checks when the user trys to change his account info
    def confirm(self,user,input,index):
        #collects new password inputs and checks they are the same
        if input == "password":
            user["password"] = self.ent.get()
            user["password_2"] = self.ent_2.get()
            # If not the same runs calls for the user to input new ones
            if user["password"] != user["password_2"]:
                self.text = 1
                self.change_page(index,input)
                return
        # If passwords match move onto username and email
        else:
            # Gets new username or email
            user[input] = self.ent.get()
        #runs through CSV File to check for duplicates
        with open("Files/Accounts.csv","r") as file:
                reader = csv.reader(file)
                for row in reader:
                    username_saved, password_saved, password_2_saved, email_saved = row
                    # If duplicates are found call for the user to input new data
                    if input == "username":
                        if user[input] == username_saved:
                            self.text = 2
                            self.user_ex = user[input]
                            self.change_page(index,input)
                            return
                    elif input == "email":
                        if user[input] == email_saved:
                            self.text = 2
                            self.user_ex = user[input]
                            self.change_page(index,input)
                            return
                    
        # If no duplicates are found move on to overwriting the relevent data
        # Opens the CSV File and saves all rows to a list
        with open("Files/Accounts.csv", "r", newline='') as file:
            reader = csv.reader(file)
            rows = list(reader)

        # Checks if the first string in each row is a match to the curent users username
        # Once the usernames match then we have the corect information and can overwrite it with the new data
        for x, row in enumerate(rows):
            # Row[0] checks for username in CSV File
            if row[0] == self.username:
                # Row[x] finds all the info in the row and over writes it
                # This part below formates the text into the corect position
                rows[x] = [user["username"],user["password"], user["password_2"], user["email"]]
                break
        # Once the correct row has been found we overwrite it below
        with open("Files/Accounts.csv", "w", newline='') as file:
            writer = csv.writer(file)
            writer.writerows(rows)
            self.username = user["username"]

        # Calls back to the menu page
        self.pages[index-1](index-1)
    
    # This Function Sets The Names of the devices to random house room names
    def set_names(self):
        lights = []
        thermostat = []
        camera = []
        plugs = []
        self.names = [lights,thermostat,camera,plugs]
        for i in range(4):
            for x in range(self.icons[i+1]["device_num"]):
                self.names[i].append(self.rooms[random.randrange(0,9)])
        return
    
    # This Function Updates the names list when the user edits the device
    def update_rooms(self,index,room,selected,x):
        self.names[selected-1][x] = room.get()
        self.device_page(selected)
    
    # This Function Rmoves the selected Device
    def remove(self,x,selected):
        self.icons[selected]["device_num"] -= 1
        self.power_mode[selected-1].pop(x)
        if selected == 1:
            self.color_2.pop(x)
        elif selected == 2:
            self.temp.pop(x)
        self.names[selected-1].pop(x)
        self.device_page(selected)

    # This Function Adds a Device when the User Selects
    def add_device(self,index,room,num):
        num = int(num)
        self.icons[index]["device_num"] += 1
        self.power_mode[index-1].append(0)
        if index == 1:
            self.color_2.insert(num-1,"#ffffff")
        elif index == 2:
            self.temp.insert(num-1,StringVar())

        self.names[index-1].insert(num-1,f"{room}")
        self.pages[5](index)

    # This Function Switchs the Selected Device To of or On depending on what the User clicks
    def power_switch(self,selected,x):
        if self.power_mode[selected-1][x] == 0:
            self.power_mode[selected-1][x] = 1
        else:
            self.power_mode[selected-1][x] = 0
        self.pages[5](selected)

    # This Function Displays the Previewd Color Output on the Lights Page
    def preview_color_func(self,i,x):
        rgb_list = []
        for x in range(3):
            rgb_list.append(self.rgb_2[i][x].get())
        self.color_2[i] = ('#%02x%02x%02x' % (rgb_list[0], rgb_list[1], rgb_list[2]))
        self.color_list[i].config(bg=self.color_2[i])

    # This function is the first page where the user can login or create a new account
    # This function has dual porpose as this function will dispaly 2 different pages depending on if index variable is a 0 or a 1
    # If index = 0 the the login page is displayed
    # If index = 1 then the Create New account page is displayed
    # Each pages has multiple variations, eg if the user inputs the incorrect password the sub_title will change to display this
    def account(self,index):
        # Calls for the frame creation
        self.frame_c()
        if index == 0:
            self.settings(index,False,False,False)
        else:
            self.settings(index,False,True,False)

        # Text lists for each of the different pages and variations
        txt = ["Username","Password","password","Enamil"]
        show = ["","*","*",""]
        title_text = ["Login","Add Account"]
        sub_text = ["Please Enter your Username and Password Below","Please Enter your New Username and Password Below", "Your Passwords Dont Match Please Try Agian","Your Password or Username is Incorect Please Try Agian","This User Already Exists"]

        # Title and sub title Frame
        frame = Frame(self.frame,bg=self.defaults[0],width=400)
        frame.grid(row=0,column=1,columnspan=3,pady=20)

        # Title Widget
        title = Label(frame,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[2],text=title_text[index])
        title.grid(row=0,column=1,columnspan=3)

        # Sub Title Widget
        sub_title = Label(frame,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[4],text=sub_text[self.sub_text])
        sub_title.grid(row=1,column=1,columnspan=3)
        self.sub_text = 1

        # Frame for the Entery widgets
        frame_1 = Frame(self.frame,bg=self.defaults[0])
        frame_1.grid(row=2,column=1,columnspan=3,pady=20)

        # This loop will display either 2 or 4 entery widgets and labels depending on what Index equals
        if index == 0:
            loop = 2
        else:
            loop = 4
        for x in range(loop):
                user_label = Label(frame_1,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[4],text=txt[x])
                user_label.grid(row=x,column=0,padx=(20,0))

                user_input = Entry(frame_1,insertbackground=self.defaults[1],bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[2],relief=self.defaults[3],bd=2,textvariable=self.inputs[x],show=show[x],width=15)
                user_input.grid(row=x,column=1,columnspan=2)
            

        # Frame for the confimation buttons and creation text/ button
        frame_2 = Frame(self.frame,bg=self.defaults[0])
        frame_2.grid(row=3,column=1,columnspan=3)

        # If index = 0 Submit button calls for Check() and will cheek if the user name is correct
        # If index = 1 Submit button calls for check() and will check if the username and email exsits plus confirm both passwords are the same
        submit = Button(frame_2,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[4],relief=self.defaults[3],text="Confirm",width=10,command=lambda:self.check(index))
        submit.grid(row=0,column=3)

        # If index = 0 then the login page is displayed and the option to create a new account is dispalyed
        if index == 0:
            # Create acc btn
            create = Label(frame_2,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[4],wraplength=225,text="Dont Have an Account Yet, No Worries Simply Create a New One")
            create.grid(row=0,column=1,columnspan=2,rowspan=2,padx=(0,20))

            # Create acc instructions
            create_btn = Button(frame_2,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[4],relief=self.defaults[3],text="Create New Account",width=10,wraplength=100,command=lambda:self.func[index+1](1))
            create_btn.grid(row=1,column=3)

    # This function is the main page of my GUI and acts as the hub
    def home_page(self,index):
        # Destroys and then recreates the frame
        self.frame_c()

        # Title Widget
        title = Label(self.frame,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[2],text="Intelligent Whare")
        title.grid(row=0,column=1,columnspan=3,pady=10)

        # Calls for the settings bar (3 btns if the top left)
        self.settings(index,True,True,False)

        # Frame for the Device btns
        frame = Frame(self.frame,bg=self.defaults[0])
        frame.grid(row=1,column=0,columnspan=3,pady=(30,0))

        # Table heading widget
        device_con = Label(frame,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[4],wraplength=100,justify=LEFT,text="Devices Conected:")
        device_con.grid(row=0,column=5,pady=(0,10),sticky=E)

        # THis loop creates the device btns and displays relevent info
        for x in range(4):
            # Retrives the images from the dictonary and then resizes + saves them
            image = self.icons[x+1][self.color[self.color_index]].resize((50,50))
            tk_image = ImageTk.PhotoImage(image)

            # Image of device type btn
            # Each btn has a diferent function
            self.btn = Button(frame,bg=self.defaults[0],relief=self.defaults[3],image=tk_image,command= lambda x=x:self.device_page(x+1))
            self.btn.grid(row=x+1,column=1,pady=(0,5))
            self.btn.image = tk_image

            # Frame holds the info widgits
            frame_1 = Frame(frame,bg=self.defaults[0],relief=self.defaults[3])
            frame_1.grid(row=x+1,column=2,columnspan=3,padx=(20,10),sticky=W)

            # Widget holds title from dictonary
            self.icon_title = Label(frame_1,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[4],text=f"{self.icons[x+1]["title"]} Controls:")
            self.icon_title.grid(row=0,column=1,columnspan=2,padx=5,sticky=W)

            # Widget holds text from dictonary
            self.icon_info = Label(frame_1,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[5],wraplength=350,text=f" {self.icons[x+1]["text"]}.")
            self.icon_info.grid(row=1,column=1,columnspan=2)
            
            # Widget holds num of device conected from dictonary
            self.icon_num = Label(frame,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[2],text=f"{self.icons[x+1]["device_num"]}")
            self.icon_num.grid(row=x+1,column=5,padx=(0,20),sticky=E)
    
    # This Function is the settings window or menu window
    # The user can costomise the window and change their user info
    def menu(self,index):
        # Frame Function call 
        self.frame_c()
        # Text for widgets + index 
        self.text = 0
        rgb_txt = ["Red","Green","Blue"]
        txt = ["username","password","email"]
        # Calls for settings bar (settings icon wont display on the back and toggle btn)
        self.settings(index,False,True,False)

        # Title Widget
        title = Label(self.frame,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[2],text="Settings")
        title.grid(row=0,column=1,columnspan=3,pady=(10,20))

        # Sub Title Widget
        sub_title = Label(self.frame,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[4],wraplength=300,text="Here you can adjust the Background Color or Change your Account Information")
        sub_title.grid(row=1,column=1,columnspan=3,pady=(0,40))

        # Frame for btn
        frame = Frame(self.frame,bg=self.defaults[0])
        frame.grid(row=2,column=1,columnspan=2,pady=20)

        # Buttons allow user to change user data
        # Each btn calls the same function but send through diferent data depending on what btn the user clicked
        for x in range(3):
            btn = Button(frame,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[4],width=13,anchor=W,text=f"Change {txt[x]}:",command= lambda input=txt[x]: self.change_page(index+1,input))
            btn.grid(row=x,column=1,pady=(0,20),sticky=W)
        
        # Frame for RGB Sliders
        frame_1 = Frame(self.frame,bg=self.defaults[0])
        frame_1.grid(row=2,column=2,columnspan=3,pady=20,padx=(10,30),sticky=E)

        # RGB Values
        r = IntVar(value=0)
        g = IntVar(value=0)
        b = IntVar(value=0)
        self.rgb = [r,g,b]

        # Loop places 3 sliders on screen, as the user adjust them the color in the color box will change in real time
        # Each slider is responsable for 1 of the 3 R G B colors
        for x in range(3):
            scale = Scale(frame_1,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[5],troughcolor=self.defaults[0],label=rgb_txt[x],from_=0,to=255,orient=HORIZONTAL,variable=(self.rgb[x]),command= lambda event: self.update())
            scale.grid(row=x,column=1,padx=10,sticky=E)
        
        # Color Preview Box
        self.color_box = Label(frame_1,bg=self.color_hex,fg=self.defaults[1],relief=self.defaults[3],width=10,height=2)
        self.color_box.grid(row=1,column=3,sticky=N)

        # Confirm btn set the whole windows background color to the smae color as preiview box
        confirm = Button(frame_1,bg=self.defaults[0],fg=self.defaults[1],text="Confirm Color Change",command= lambda: self.change_color(index))
        confirm.grid(row=2,column=3,pady=10,sticky=S)

        # Calls for function to reset the page
        self.update()

    # This function is a bitch
    # This function allows the user to input new information to overright their old data
    # This function will change depending on what the user clicks on the previous page
    def change_page(self,index,input):
        self.page_u = input
        #u have seen these before nothing new here
        self.frame_c()
        self.settings(index,False,True,False)

        # Title Widget
        title = Label(self.frame,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[2],text=f"Change {input}")
        title.grid(row=0,column=1,columnspan=3,pady=10)

        # Opens the CSV File and finds the curent user data and saves them to coresponding variables
        with open("Files/Accounts.csv","r") as file:
                reader = csv.reader(file)
                for row in reader:
                    username_saved, password_saved, password_2_saved, email_saved = row
                    if self.username == username_saved:
                        # User info saved in a dictonary 
                        user = {
                            "username": username_saved,
                            "password": password_saved,
                            "password_2": password_2_saved,
                            "email": email_saved
                        }
                        break
        
        # Text for alternate page formats
        txt = [f"Change {user["username"]} {input} below",f"Your Passwords Didnt Match Please re-enter them below",f"{input} '{self.user_ex}' Already Exsists Please Select a Different One"]

        # Text is diplayed here and will change depending on the user
        user_lab = Label(self.frame,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[4],wraplength=300,justify=CENTER,text=txt[self.text])
        user_lab.grid(row=1,column=1,columnspan=3,pady=(20,60))

        # Frame stores labels and entery boxs
        frame = Frame(self.frame,bg=self.defaults[0])
        frame.grid(row=2,column=1,columnspan=3)

        # Labels of what the user is changing
        lab = Label(frame,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[4],justify=LEFT,text=f"Please Enter your New {input}:")
        lab.grid(row=2,column=1,padx=10,pady=(20,0),sticky=W)
        
        # Entery Box for new date
        self.ent = Entry(frame,insertbackground=self.defaults[1],bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[4])
        self.ent.grid(row=2,column=2,pady=(20,0),sticky=N)

        # If the user wants to change the password the GUI will dispaly 2 entery boxs, the second to confirm the password twice
        if input == "password":
            # Confirm Pasword Label
            lab_2 = Label(frame,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[4],justify=LEFT,text=f"Please Confirm your New {input}:")
            lab_2.grid(row=3,column=1,padx=10,pady=(20,0),sticky=W)
            
            # Confirm Password entry box
            self.ent_2 = Entry(frame,insertbackground=self.defaults[1],bg=self.defaults[0],fg=self.defaults[1],bd=2,font=self.defaults[4])
            self.ent_2.grid(row=3,column=2,pady=(20,0),sticky=N)
        
        # Submit btn calls for the Check_2() Function
        btn = Button(self.frame,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[2],text=f"Confirm {input} Change",command= lambda:self.confirm(user,input,index))
        btn.grid(row=3,column=2,pady=20)
    
    def device_page(self,index):
        # Used for saving input
        self.btn_clicked = index
        power_toggle = ["On","Off"]
        # RGB Values
        rgb_txt = ["Red","Green","Blue"]
        self.scale_list = []
        self.color_list = []

        # These fuckers agian
        self.frame_c()
        self.settings(5,True,True,True)
        
        # Text For title
        txt = self.icons[index]["title"]
        
        # Title Widget
        title = Label(self.frame,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[2],text=txt)
        title.grid(row=0,column=1,columnspan=3,pady=20)

        # Sub Title wiget
        sub_title = Label(self.frame,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[4],text=f"Adjust or View your Conected Devices")
        sub_title.grid(row=1,column=1,columnspan=3)

        # Scroll Frame
        s_frame = Frame(self.frame,bg=self.defaults[0])
        s_frame.grid(row=2,column=1,columnspan=3,pady=10,sticky=NS)

        # Canvas Kinda confuses me but ill try my best to explane
        # The Cancas is the area where the scrolled opjects can go
        canvas = Canvas(s_frame,bg=self.defaults[0],bd=0,highlightthickness=0,width=500)
        canvas.grid(row=0,column=0,sticky=NSEW)

        #This is the Scroll Bar on the side of the canvas that allows the user to scroll though the widgets
        scrollbar = Scrollbar(s_frame, orient="vertical",command=canvas.yview)
        scrollbar.grid(row=0,column=3,sticky=NS)
        
        # Im Not Exactly sure what this does but its nessacery
        # As far as i ca Tell This Configs the Canvas To allow It to be Scrolled and sets it on screen kinda like a grid/ pack
        canvas.configure(yscrollcommand=scrollbar.set)

        # Creates Frame inside the Canvas to hold Widgets
        frame = Frame(canvas,bg=self.defaults[0])
        canvas.create_window((0, 0),window=frame,anchor=NW)

        # Fills The Canvas With Widgets Depeding on how many devices are regestered
        for x in range(self.icons[index]["device_num"]):
            #Sets the scale_list to an empty list (an array in a array (Mother fuckin Array Ception))
            self.scale_list.append([])

            # Sets the padding depending on what the device page the user clicks
            if self.btn_clicked > 2:
                padding = (5,25)
            else:
                padding = (5,0)


            # Basic Frame With a Border
            frame_scroll = Frame(frame,bg=self.defaults[0],highlightbackground=self.defaults[1],highlightthickness=2)
            frame_scroll.grid(row=x,column=0,padx=5,pady=(0,15),sticky=W)

            # Title Widget
            title_scroll = Label(frame_scroll,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[4],anchor=W,width=27,text=f"{x+1}. {self.names[index-1][x]}")
            title_scroll.grid(row=0,column=0,pady=(0,5),sticky=NW)

            
            # Frameception
            frame_btn = Frame(frame_scroll,bg=self.defaults[0])
            frame_btn.grid(row=0,column=1,pady=padding,sticky=E)

            # IF the userr Selects Lights then The R,G,B Sliders are added to the Main Widgets
            if self.btn_clicked == 1:
                #Frame For the Sliders
                frame_scale = Frame(frame_scroll,bg=self.defaults[0])
                frame_scale.grid(row=1,column=0,columnspan=2,pady=(5,0),sticky=W)
                
                # Creates a List of Int Vars
                r = IntVar(value=255)
                g = IntVar(value=255)
                b = IntVar(value=255)
                self.rgb_2.append([r,g,b])

                # Loop Creates 3 Sliders coresponding to R,G,B
                for i in range(3):
                    # R,G,B Sliders
                    scale = Scale(frame_scale,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[5],troughcolor=self.defaults[0],label=rgb_txt[i],from_=0,to=255,orient=HORIZONTAL,variable=self.rgb_2[x][i],command= lambda event,i=i, x=x: self.preview_color_func(x,i))
                    scale.grid(row=1,column=i,padx=15,pady=(0,5),sticky=E)

                # Output For the Sliders
                self.color_preview_device = Label(frame_scale,bg=self.color_2[x],relief=self.defaults[3],width=10,height=3)
                self.color_preview_device.grid(row=1,column=4,pady=(0,3))
                # Adds each Dispaly to a list so all of the displays wont change when the user changes the color
                self.color_list.append(self.color_preview_device)
            
            # If the User selects Thermostat Then a Slider Is added
            elif self.btn_clicked == 2:
                self.temp.append(StringVar())
                scale = Scale(frame_scroll,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[5],troughcolor=self.defaults[1],highlightbackground=self.defaults[0],bd=0,label="Temprature In Degrees",variable=self.temp[x],from_=18,to=28,orient=HORIZONTAL,)
                scale.grid(row=1,column=0,padx=10,sticky=EW)

            # BTN For Editing the Device
            btn = Button(frame_btn,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[5],text="Edit",wraplength=50,width=5,height=2, command=lambda x=x, selected=index: self.edit(6,x,selected))
            btn.grid(row=1,column=3,padx=5,sticky=NS)

            # BTN For Power Widget
            power = Button(frame_btn,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[5],width=7,height=2,justify=LEFT,text=f"Power {power_toggle[self.power_mode[index-1][x]]}",command= lambda x=x, index=index: self.power_switch(index,x))
            power.grid(row=1,column=4,sticky=W)

            #BTN For Removing the Device
            btn_remove = Button(frame_btn,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[5],text="Remove Device",wraplength=50,width=7,height=2, command=lambda x=x, selected=index: self.remove(x,selected))
            btn_remove.grid(row=1,column=5,padx=5,sticky=NS)

        # Sets the Small bar in the Scroll Bar that the user clicks and holds to scroll
        frame.update_idletasks()
        #Sets the Space of the Canvas
        # This Line of Code can go to Hell I Hate it so much 
        canvas.config(scrollregion=canvas.bbox("all"))

    # This Function Is the Edit Device Page
    def edit(self,index,x,selected):
        # Must be the LAst time Right?
        self.frame_c()
        self.settings(selected+5,True,True,False)
        
        # Title Widget
        title = Label(self.frame,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[2],text=f"Edit {self.names[selected-1][x]} \n{self.icons[selected]["title"]}")
        title.grid(row=0,column=1,columnspan=3,pady=(15,30))

        # Sub Title wiget
        sub_title = Label(self.frame,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[4],text=f"Change the Location Displayed Of this Device")
        sub_title.grid(row=1,column=1,columnspan=3,pady=(0,70))

        #Frame for widgets (You Get it By now)
        frame = Frame(self.frame,bg=self.defaults[0])
        frame.grid(row=2,column=1,columnspan=3)

        # Widget That Holds Text 
        info = Label(frame,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[4],text=f"Select The Room \nThis Device Is located In")
        info.grid(row=1,column=1,padx=(0,15))

        # String VAriable to Store the Dropbox selected Output in
        room = StringVar(value="Master Bedroom")

        # DropBox Widget
        drop = OptionMenu(frame,room,*self.rooms,)
        drop.config(bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[4])
        drop.grid(row=1,column=2,padx=(15,0))

        # Submit BTN Widget Calls The edit() Function
        btn = Button(frame,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[4],width=10,height=2,text="Update",command= lambda room=room : self.update_rooms(index,room,selected,x))
        btn.grid(row=2,column=2,pady=(10,0),padx=(20,0))

    # This Function allows The User to Add Devices
    def add(self,index):
        # For Fucks sack this better be the last one
        self.frame_c()
        self.settings(index,True,True,False)

        # Text List
        txt = ["Select Room","Select Number"]
        
        # Title Widget
        title = Label(self.frame,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[2],wraplength=250,text=f"Add Device In {self.icons[index-10]["title"]} Room")
        title.grid(row=0,column=1,columnspan=3,pady=(15,30))

        # Sub Title wiget
        sub_title = Label(self.frame,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[4],text=f"Select The Room and Number For this New device")
        sub_title.grid(row=1,column=1,columnspan=3,pady=(0,30))

        #Frame Stores Widgets
        frame = Frame(self.frame,bg=self.defaults[0])
        frame.grid(row=2,column=1,columnspan=3)

        # Lists that contain the options for the Drop box and the Defualt inputs plus they are StingVars()
        defualt = [StringVar(value="Master Bedroom"),StringVar(value="1")]
        options = [self.rooms,range(1,(self.icons[index-10]["device_num"])+2)]

        #Loop For Drop Box
        for x in range(2):
            # TExt Widget
            info = Label(frame,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[4],justify=LEFT,text=f"{txt[x]}:")
            info.grid(row=x,column=1,sticky=W)
             
            # Drop Box Widget
            drop = OptionMenu(frame,defualt[x],*options[x],)
            drop.config(bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[4],wraplength=100,width=10,height=2)
            drop.grid(row=x,column=2,padx=(15,0))

        # Submit BTN Widget
        enter = Button(frame,bg=self.defaults[0],fg=self.defaults[1],font=self.defaults[4],text="Add Device",command= lambda: self.add_device(index-10,defualt[0].get(),defualt[1].get()))
        enter.grid(row=3,column=1,columnspan=3,pady=(20,0))

# Runs the class 
# Chat GPT Helped With this 
if __name__ == "__main__":
    Display()