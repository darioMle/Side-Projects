#trying to use OOP for my first project
#simple UNO game


#imports
import time
import random


class Card:
    #the two arrays for cards
    player_cards = []
    bot_cards = []

    #general
    colours = ["green", "red", "blue", "yellow"]
    rare_cards = ["colour_change"]
    normal_cards = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 23] 
    
    def __init__ (self, number, colour: str, owner: str):

        #errors
        if number not in ("colour_change", "+2", "+4"):
            assert number >= 1 and number <= 9, f"Your number ({number}) has to be between 1 and 9"
        
        if colour != "special!":
            assert colour in self.colours, f"Your colour ({colour}) has to be a real colour or special"
            
        assert owner in ("bot", "player"), f"Your player ({owner}) has to be either bot or player"

        #variables
        self.number = number
        self.colour = colour
        self.owner = owner

        #owner appending
        if owner == "player":
            Card.player_cards.append(self)

        else:
            Card.bot_cards.append(self)



        
    def playable(self, current_card, current_colour):
        
        #is it playable?
        if current_card is None or self.number == current_card.number or self.colour == current_colour or self.colour == "special!":
             return True

        else:
            return False
    


    def __repr__ (self):
        #stores each object readably
        return f"{self.number} {self.colour}"






class Game:

    def __init__(self):
        #variables
        self.current_card = None
        self.current_colour = None
        self.lp = None


    def __repr__(self):
        #stores it like this
        return f"The current colour is {self.current_colour} and the current card is {self.current_card}"


    def typeout(self, text, delay=0.01):
        #to type out text (cool)
        for letter in text:
            print(letter, end="", flush=True)
            time.sleep(delay)
        print()


    def show_player_cards(self):
        #print current player cards to the screen 

        print(f"These are your {len(Card.player_cards)} cards:")
        print()

        for card in Card.player_cards:
            print(card)

        print()
        print("Or 'pass' to gain a new card.")
        print()


    def generate_card(self, user):
        #make a new card

        number = random.choice(Card.normal_cards)
        colour = random.choice(Card.colours)

        if number == 10 or number == 11: #I did this to make sure there are SOME specials and this adds them
            number = "colour_change"
            colour = "special!"

        elif number == 23: #these are the +4 cards
            number = "+4"
            colour = "special!"

            
        #stores card
        Card(number, colour, user)


    def plus(self, player, number: int):
        if player == "Bot": #if the bot is getting "hit"
            print("The bot has gained", number, "cards")
            
            for loop in range(number):
                self.generate_card("bot") #generate the desired number of cards depedning on number put down

            

        else:
            print("The bot has used a +4")
            for loop in range(number):
                self.generate_card("player") #generate the desired number of cards depedning on number put down
                print("Your new card is:", Card.player_cards[-1])

            
                

        
    def bot_starts(self):
        i = random.randrange(len(Card.bot_cards)) #choose a random index from the list

        self.current_card = Card.bot_cards[i]

        if self.current_card.colour == "special!":
            self.current_colour = random.choice(Card.colours) #if it is special then it does a random colour
            
        else:
            self.current_colour = self.current_card.colour


        print("-------------------------------")

        #displays for the user

        if self.current_card.colour == "special!":
            if self.current_card.number == "+4":
                game.plus("Player", 4)
            
            else:    
                print("The bot puts down", self.current_card, "and chooses", self.current_colour)
        
        else:
            print("The bot puts down", self.current_card)

        

        Card.bot_cards.pop(i) #deletes the index (card) completely from the list
        self.lp = "bot" #last played was bot
        print("-------------------------------")


    def player_starts(self):
        while True:
            #if player starts
            print("-------------------------------")
            print("What card do you want to put down?")
            which = input().strip().split()

            if len(which) < 2: #if the input is smaller than 2
                print("Try again")
                continue

            found = False #(if the card is found)

            for i in range(len(Card.player_cards)):
                card = Card.player_cards[i] #to simplify

                if str(card.number) == which[0] and card.colour == which[-1].lower():
                    self.current_card = card #if the card matches with your deck it assigns it

                    if card.colour == "special!" and card.number == "colour_change":
                        print("What colour do you choose?")
                        self.current_colour = input().strip().lower() #if the card is special you get to input the new colour

                        while self.current_colour not in Card.colours:
                            #while the colour is wrong
                            print("Try again")
                            self.current_colour = input().strip().lower()

                              
                    elif card.colour == "special!" and card.number == "+4":
                        print("What colour do you choose?")
                        self.current_colour = input().strip().lower() #if the card is special you get to input the new colour

                        while self.current_colour not in Card.colours:
                            #while the colour is wrong
                            print("Try again")
                            self.current_colour = input().strip().lower()

                        game.plus("Bot", 4)   


                    else:
                        self.current_colour = card.colour

                    print("You put down", self.current_card)

                    Card.player_cards.pop(i) #deletes from list
                    found = True
                    break

            if found:
                break 
    
            else:
                print("Try again - note that you cannot pass")


    def play(self):
        
        while True:
            if self.lp == "bot": # if last played was bot
                print(f"What card do you want to put down?  (Current Card: {self.current_card}, Current Colour: {self.current_colour})")
                possible_card = input().strip().split()
                print("-------------------------------")

                if possible_card and possible_card[0].lower() == "pass":  
                    self.generate_card("player") #give new card
                    print("Your new card is", Card.player_cards[-1]) #display new card
                    self.lp = "player" # last played is player
                    break

                if len(possible_card) < 2:
                    print("Try again")
                    print("-------------------------------")
                    continue

                found = False
                for i in range(len(Card.player_cards)):
                    
                    card = Card.player_cards[i]

                    if str(card.number) == possible_card[0] and card.colour == possible_card[1]:

                        if Card.player_cards[i].playable(self.current_card, self.current_colour): # if card is special
                            
                            if card.colour == "special!" and card.number == "colour_change":
                                print("What colour do you choose?")
                                self.current_colour = input().strip().lower() #if the card is special you get to input the new colour

                                while self.current_colour not in Card.colours:
                                    #while the colour is wrong
                                    print("Try again")
                                    self.current_colour = input().strip().lower()
              
                                    
                            elif card.colour == "special!" and card.number == "+4":
                                print("What colour do you choose?")
                                self.current_colour = input().strip().lower() #if the card is special you get to input the new colour

                                while self.current_colour not in Card.colours:
                                    #while the colour is wrong
                                    print("Try again")
                                    self.current_colour = input().strip().lower()

                                game.plus("Bot", 4)

                

                                self.current_card = Card.player_cards[i] 
                                print("You put down", self.current_card, "and chose", self.current_colour) # finished outut for specials
                                print("-------------------------------")
                                found = True
                                Card.player_cards.pop(i) #delete card from array
                                self.lp = "player" #last played was player
                                break

                            print("You have put down", Card.player_cards[i]) #usual code ran if the card is not special
                            print("-------------------------------")
                            found = True
                            #set both currents to whatever the card is
                            self.current_card = Card.player_cards[i]
                            if card.colour != "special!":
                                self.current_colour = card.colour
                                
                            Card.player_cards.pop(i) #delete card from array
                            self.lp = "player" #last played was player
                            break

                if not found:
                    print("Try again") 

                self.show_player_cards() #always go back to this at the end
                
                if not Card.player_cards:
                    break




            elif self.lp == "player": #if player played last
                possible_choices = [] 
                
                for i in range(len(Card.bot_cards)):
                    Card.bot_cards[i].playable(self.current_card, self.current_colour) 

                    if Card.bot_cards[i].playable(self.current_card, self.current_colour):
                        possible_choices.append(i) #possible playable cards


                if len(possible_choices) == 0: #if the bot has no choices
                    print("-------------------------------")
                    print("The bot passed and gained a card")
                    print("-------------------------------")  
                    self.generate_card("bot") #give bot a card
                    self.lp = "bot" # last played was bot
                    break
        
                choice = random.choice(possible_choices) #if the bot has choice, it goes to this

                if Card.bot_cards[choice].colour == "special!":
                    self.current_colour = random.choice(Card.colours) #choose a colour
                    self.current_card = Card.bot_cards[choice]
                    
                    if self.current_card.number == "+2":
                        game.plus("Player", 2)

                    elif self.current_card.number == "+4":
                        game.plus("Player", 4)
                    
                    print("-------------------------------")
                    print("The bot puts down", self.current_card, "and chooses", self.current_colour)
                    print("-------------------------------")  
                    Card.bot_cards.pop(choice) #delete from bot cards
                    self.lp = "bot" # last played was bot
                    break

                print("-------------------------------") #this is the usual repsonse if the bot puts down a normal card 
                print("The bot puts down", Card.bot_cards[choice])
                print("-------------------------------")  
                self.current_card = Card.bot_cards[choice]
                self.current_colour = Card.bot_cards[choice].colour
                Card.bot_cards.pop(choice)
                self.lp = "bot" # last played was bot
                break

    
#creates a "game" 
game = Game()


#that's me!
game.typeout("Hello, this is UNO made by dario!")
print("-------------------------------")


#generate cards
for loop in range(7):
    game.generate_card("player")

for loop in range(7):
    game.generate_card("bot")


#display cards
game.show_player_cards()

#chooses who starts
starting = ["player", "bot"]
starts = random.choice(starting)
game.typeout(f"the {starts} is starting!")


#uses correct function depending
if starts == "bot":
    game.bot_starts()
    game.lp = "bot" #last player was bot

else:
    game.player_starts()
    game.lp = "player" #last player was the playter


#general loop of game
while len(Card.player_cards) != 0 and len(Card.bot_cards) != 0:
    game.play()

#user wins
if len(Card.player_cards) == 0:
    print("-------------------------------")
    print("You win!")

#bot wins
else:
    print("-------------------------------")
    print("The bot wins!")

    
