; Rules use domain answers as their context, not numbered node transitions.
(defrule ask-cover-band
  (answer (attribute reeds) (value manual-tasks))
  (not (answer (attribute cover-band)))
  (not (active-question))
  (not (conclusion))
  =>
  (assert (active-question (attribute cover-band))))
(defrule conclude-saxophone
  (answer (attribute cover-band) (value own-solo))
  (not (conclusion))
  =>
  (assert (conclusion (instrument saxophone) (text "Saxophone"))))
(defrule conclude-clarinet
  (answer (attribute cover-band) (value definitely-not))
  (not (conclusion))
  =>
  (assert (conclusion (instrument clarinet) (text "Clarinet"))))

(defrule ask-sound-style
  (answer (attribute reeds) (value too-much-hassle))
  (not (answer (attribute sound-style)))
  (not (active-question))
  (not (conclusion))
  =>
  (assert (active-question (attribute sound-style))))
(defrule conclude-trumpet
  (answer (attribute sound-style) (value louder))
  (not (conclusion))
  =>
  (assert (conclusion (instrument trumpet) (text "Trumpet"))))
(defrule conclude-flute
  (answer (attribute sound-style) (value elegant))
  (not (conclusion))
  =>
  (assert (conclusion (instrument flute) (text "Flute"))))

(defrule ask-reeds
  (answer (attribute challenge) (value life-too-short))
  (not (answer (attribute reeds)))
  (not (active-question))
  (not (conclusion))
  =>
  (assert (active-question (attribute reeds))))
(defrule conclude-bassoon
  (answer (attribute reeds) (value like-challenge))
  (not (conclusion))
  =>
  (assert (conclusion (instrument bassoon) (text "Bassoon"))))

(defrule ask-challenge
  (answer (attribute condensation) (value music-above-hygiene))
  (not (answer (attribute challenge)))
  (not (active-question))
  (not (conclusion))
  =>
  (assert (active-question (attribute challenge))))
(defrule conclude-oboe
  (answer (attribute challenge) (value bring-it-on))
  (not (conclusion))
  =>
  (assert (conclusion (instrument oboe) (text "Oboe"))))

(defrule ask-condensation
  (answer (attribute heavy-weights) (value not-a-wimp))
  (not (answer (attribute condensation)))
  (not (active-question))
  (not (conclusion))
  =>
  (assert (active-question (attribute condensation))))
(defrule ask-jokes
  (answer (attribute condensation) (value stay-dry))
  (not (answer (attribute jokes)))
  (not (active-question))
  (not (conclusion))
  =>
  (assert (active-question (attribute jokes))))
(defrule conclude-cello
  (answer (attribute jokes) (value sensitive))
  (not (conclusion))
  =>
  (assert (conclusion (instrument cello) (text "Cello"))))
(defrule conclude-viola
  (answer (attribute jokes) (value good-laugh))
  (not (conclusion))
  =>
  (assert (conclusion (instrument viola) (text "Viola"))))

(defrule ask-sit-or-stand
  (answer (attribute orchestra) (value baroque))
  (not (answer (attribute sit-or-stand)))
  (not (active-question))
  (not (conclusion))
  =>
  (assert (active-question (attribute sit-or-stand))))
(defrule conclude-lute
  (answer (attribute sit-or-stand) (value sitteth))
  (not (conclusion))
  =>
  (assert (conclusion (instrument lute) (text "Lute"))))
(defrule conclude-harpsichord
  (answer (attribute sit-or-stand) (value standeth))
  (not (conclusion))
  =>
  (assert (conclusion (instrument harpsichord) (text "Harpsichord"))))

(defrule ask-rhythm-timing
  (answer (attribute neighbours) (value with-a-passion))
  (not (answer (attribute rhythm-timing)))
  (not (active-question))
  (not (conclusion))
  =>
  (assert (active-question (attribute rhythm-timing))))
(defrule conclude-percussion
  (answer (attribute rhythm-timing) (value human-metronome))
  (not (conclusion))
  =>
  (assert (conclusion (instrument percussion) (text "Percussion"))))
(defrule conclude-trombone
  (answer (attribute rhythm-timing) (value ok))
  (not (conclusion))
  =>
  (assert (conclusion (instrument trombone) (text "Trombone"))))

(defrule ask-neighbours
  (answer (attribute house-space) (value compact))
  (not (answer (attribute neighbours)))
  (not (active-question))
  (not (conclusion))
  =>
  (assert (active-question (attribute neighbours))))
(defrule ask-folk-music
  (answer (attribute neighbours) (value quite-nice))
  (not (answer (attribute folk-music)))
  (not (active-question))
  (not (conclusion))
  =>
  (assert (active-question (attribute folk-music))))
(defrule conclude-folk-guitar
  (answer (attribute folk-music) (value flowers))
  (not (conclusion))
  =>
  (assert (conclusion (instrument acoustic-guitar) (text "Acoustic Guitar"))))
(defrule conclude-digital-piano
  (answer (attribute folk-music) (value not-a-hippy))
  (not (conclusion))
  =>
  (assert (conclusion (instrument digital-piano) (text "Digital Piano"))))

(defrule ask-heavy-weights
  (answer (attribute orchestra) (value symphony))
  (not (answer (attribute heavy-weights)))
  (not (active-question))
  (not (conclusion))
  =>
  (assert (active-question (attribute heavy-weights))))
(defrule ask-jazz
  (answer (attribute heavy-weights) (value superman))
  (not (answer (attribute jazz)))
  (not (active-question))
  (not (conclusion))
  =>
  (assert (active-question (attribute jazz))))
(defrule conclude-double-bass
  (answer (attribute jazz) (value sure-thing))
  (not (conclusion))
  =>
  (assert (conclusion (instrument double-bass) (text "Double Bass"))))
(defrule conclude-tuba
  (answer (attribute jazz) (value noise))
  (not (conclusion))
  =>
  (assert (conclusion (instrument tuba) (text "Tuba"))))

(defrule ask-orchestra
  (answer (attribute house-space) (value plenty))
  (not (answer (attribute orchestra)))
  (not (active-question))
  (not (conclusion))
  =>
  (assert (active-question (attribute orchestra))))
(defrule conclude-orchestra-noise
  (answer (attribute orchestra) (value too-many-people))
  (not (conclusion))
  =>
  (assert (conclusion (instrument piano) (text "Piano"))))

(defrule ask-house-space
  (or (answer (attribute family-mad) (value not-a-brat)) (answer (attribute centre-of-attention) (value team-player)))
  (not (answer (attribute house-space)))
  (not (active-question))
  (not (conclusion))
  =>
  (assert (active-question (attribute house-space))))
(defrule conclude-organ
  (answer (attribute house-space) (value church))
  (not (conclusion))
  =>
  (assert (conclusion (instrument organ) (text "Organ"))))

(defrule ask-centre-of-attention
  (answer (attribute composer) (value not-particularly))
  (not (answer (attribute centre-of-attention)))
  (not (active-question))
  (not (conclusion))
  =>
  (assert (active-question (attribute centre-of-attention))))
(defrule conclude-star
  (answer (attribute centre-of-attention) (value star))
  (not (conclusion))
  =>
  (assert (conclusion (instrument piano) (text "Piano"))))

(defrule conclude-mccartney
  (answer (attribute composer-style) (value mccartney))
  (not (conclusion))
  =>
  (assert (conclusion (instrument acoustic-guitar) (text "Acoustic Guitar"))))

(defrule ask-family-mad
  (answer (attribute practice-time) (value just-playing))
  (not (answer (attribute family-mad)))
  (not (active-question))
  (not (conclusion))
  =>
  (assert (active-question (attribute family-mad))))
(defrule conclude-recorder
  (answer (attribute family-mad) (value wouldnt-i-just))
  (not (conclusion))
  =>
  (assert (conclusion (instrument recorder) (text "Recorder"))))

(defrule ask-composer
  (answer (attribute musical-ability) (value some))
  (not (answer (attribute composer)))
  (not (active-question))
  (not (conclusion))
  =>
  (assert (active-question (attribute composer))))
(defrule ask-composer-style
  (answer (attribute composer) (value yes))
  (not (answer (attribute composer-style)))
  (not (active-question))
  (not (conclusion))
  =>
  (assert (active-question (attribute composer-style))))
(defrule conclude-mozart
  (answer (attribute composer-style) (value mozart))
  (not (conclusion))
  =>
  (assert (conclusion (instrument piano) (text "Piano"))))

(defrule ask-nerves
  (answer (attribute musical-ability) (value amazing))
  (not (answer (attribute nerves)))
  (not (active-question))
  (not (conclusion))
  =>
  (assert (active-question (attribute nerves))))
(defrule conclude-french-horn
  (answer (attribute nerves) (value steel))
  (not (conclusion))
  =>
  (assert (conclusion (instrument french-horn) (text "French Horn"))))
(defrule conclude-piano-nerves
  (answer (attribute nerves) (value not-quite))
  (not (conclusion))
  =>
  (assert (conclusion (instrument piano) (text "Piano"))))

(defrule ask-musical-ability
  (answer (attribute unlimited-resources) (value not-really))
  (not (answer (attribute musical-ability)))
  (not (active-question))
  (not (conclusion))
  =>
  (assert (active-question (attribute musical-ability))))
(defrule conclude-comb
  (answer (attribute musical-ability) (value not-an-iota))
  (not (conclusion))
  =>
  (assert (conclusion (instrument comb-and-tissue-paper) (text "Comb and Tissue Paper"))))

(defrule ask-unlimited-resources
  (answer (attribute age-range) (value age-13-plus))
  (not (answer (attribute unlimited-resources)))
  (not (active-question))
  (not (conclusion))
  =>
  (assert (active-question (attribute unlimited-resources))))
(defrule conclude-harp
  (answer (attribute unlimited-resources) (value yes))
  (not (conclusion))
  =>
  (assert (conclusion (instrument harp) (text "Harp"))))

(defrule ask-practice-time
  (or (answer (attribute age-range) (value age-6-12))
      (answer (attribute child-prodigy) (value happy-to-play)))
  (not (answer (attribute practice-time)))
  (not (active-question))
  (not (conclusion))
  =>
  (assert (active-question (attribute practice-time))))

(defrule recommend-piano-from-practice
  (answer (attribute practice-time) (value yes))
  (not (conclusion))
  =>
  (assert (conclusion (instrument piano) (text "Piano"))))
(defrule ask-age
  (not (answer (attribute age-range)))
  (not (active-question))
  (not (conclusion))
  =>
  (assert (active-question (attribute age-range))))

(defrule ask-child-prodigy
  (answer (attribute age-range) (value age-0-5))
  (not (answer (attribute child-prodigy)))
  (not (active-question))
  (not (conclusion))
  =>
  (assert (active-question (attribute child-prodigy))))

(defrule recommend-violin
  (answer (attribute child-prodigy) (value yes))
  (not (conclusion))
  =>
  (assert (conclusion (instrument violin) (text "Violin"))))
