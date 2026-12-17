; All domain data belongs to CLIPS, never the Python GUI.
(deftemplate answer (slot attribute (type SYMBOL)) (slot value (type SYMBOL)))
(deftemplate question
  (slot attribute (type SYMBOL)) (slot text (type STRING))
  (slot mode (type SYMBOL) (allowed-symbols single multiple) (default single))
  (multislot values (type SYMBOL)) (multislot labels (type STRING)))
(deftemplate active-question (slot attribute (type SYMBOL)))
(deftemplate conclusion (slot instrument (type SYMBOL)) (slot text (type STRING)))

(deffacts practice-data
  (question (attribute practice-time)
    (text "Are you prepared to put in a lot of practice time?")
    (values yes just-playing)
    (labels "Yes" "No, I just want to get playing as quickly as possible")))

(deffacts data-unlimited-resources
  (question (attribute unlimited-resources) (text "Do you have unlimited time, lots of money and a van?")
    (values yes not-really)
    (labels "Yes \u2014 I've also got a chauffeur" "Not really")))

(deffacts data-musical-ability
  (question (attribute musical-ability) (text "Do you consider yourself to have some musical ability?")
    (values amazing not-an-iota some)
    (labels "Yes, I'm amazing" "Not an iota" "I have some")))

(deffacts data-nerves
  (question (attribute nerves) (text "Do you have nerves and an upper lip of steel?")
    (values not-quite steel)
    (labels "Not quite" "That sounds just like me")))

(deffacts data-composer
  (question (attribute composer) (text "Fancy yourself as a composer?")
    (values yes not-particularly)
    (labels "Yes \u2014 roll over Beethoven" "Not particularly")))
(deffacts data-composer-style
  (question (attribute composer-style) (text "Are you more Mozart or more McCartney?")
    (values mozart mccartney)
    (labels "Mozart" "McCartney")))

(deffacts data-family-mad
  (question (attribute family-mad) (text "Do you want to drive your family mad?")
    (values wouldnt-i-just not-a-brat)
    (labels "Wouldn't I just" "I'm not a brat!")))

(deffacts data-centre-of-attention
  (question (attribute centre-of-attention) (text "Do you want to be centre of attention?")
    (values star team-player)
    (labels "Yes, I'm gonna be a star" "Not really, I'm a team player")))

(deffacts data-house-space
  (question (attribute house-space) (text "Do you have a big house?")
    (values church plenty compact)
    (labels "I live in a church" "There's plenty of room" "It's more compact and bijou")))

(deffacts data-orchestra
  (question (attribute orchestra) (text "Do you want to play in an orchestra?")
    (values too-many-people symphony baroque)
    (labels "Too many people, too much noise" "My life is like a symphony!" "Only if it's Baroque")))

(deffacts data-heavy-weights
  (question (attribute heavy-weights) (text "Do you enjoy lifting heavy weights?")
    (values superman not-a-wimp)
    (labels "I'm often mistaken for Superman" "I'm not a wimp, but...")))
(deffacts data-jazz
  (question (attribute jazz) (text "Do you fancy a bit of jazz on the side?")
    (values sure-thing noise)
    (labels "Sure thing, cat!" "Jazz isn't music, it's noise")))

(deffacts data-neighbours
  (question (attribute neighbours) (text "Do you hate your neighbours?")
    (values with-a-passion quite-nice)
    (labels "With a passion" "No, they're quite nice")))
(deffacts data-folk-music
  (question (attribute folk-music) (text "Do you like folk music?")
    (values flowers not-a-hippy)
    (labels "I always wear flowers in my hair" "I'm not a hippy")))

(deffacts data-rhythm-timing
  (question (attribute rhythm-timing) (text "Do you have a good sense of rhythm & timing?")
    (values human-metronome ok)
    (labels "I'm a human metronome" "It's OK I guess")))

(deffacts data-sit-or-stand
  (question (attribute sit-or-stand) (text "Dost thou wish to sit or stand?")
    (values sitteth standeth)
    (labels "Sitteth" "Standeth")))

(deffacts data-condensation
  (question (attribute condensation) (text "Do you have an aversion to spit or condensation?")
    (values music-above-hygiene stay-dry)
    (labels "Music above hygiene" "Yuck, I prefer staying dry")))
(deffacts data-jokes
  (question (attribute jokes) (text "Do you mind being the butt of people's jokes?")
    (values sensitive good-laugh)
    (labels "Couldn't do it, I'm terribly sensitive" "I love a good laugh")))

(deffacts data-challenge
  (question (attribute challenge) (text "Do you want a challenge?")
    (values life-too-short bring-it-on)
    (labels "Life's too short" "Bring it on, give me a real challenge!")))

(deffacts data-reeds
  (question (attribute reeds) (text "Do you mind fiddling about with reeds?")
    (values like-challenge too-much-hassle manual-tasks)
    (labels "I like a challenge" "That sounds like way too much hassle" "I love frustrating manual tasks")))

(deffacts data-sound-style
  (question (attribute sound-style) (text "Loud and bold or soft and elegant?")
    (values louder elegant)
    (labels "Louder!!!" "Elegant, please")))

(deffacts data-cover-band
  (question (attribute cover-band) (text "Do you want to moonlight in an 80's cover band?")
    (values own-solo definitely-not)
    (labels "If I get my own solo" "Definitely NOT")))

(deffacts dialogue-data
  (question (attribute age-range) (text "How old are you?")
    (values age-0-5 age-6-12 age-13-plus) (labels "0-5" "6-12" "13+"))
  (question (attribute child-prodigy)
    (text "Are you really doing this quiz? Impressive! Do your parents want you to be a child prodigy?")
    (values yes happy-to-play) (labels "Yes!" "No, I'm happy just to play")))
