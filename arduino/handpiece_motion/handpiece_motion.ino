// Handpiece motion interlock (Arduino Uno / Nano)
//
// Two digital outputs of an optical motion sensor (channels A and B) are watched.
// While either channel keeps changing, the handpiece is moving: the relay is switched
// on and "move" is sent over the serial port. When neither channel changes for
// IDLE_MS, the relay is switched off and "notmove" is sent.
//
// Cleaned version of the 2021 prototype sketch (see the repository README for the
// changes). Not a safety-rated interlock.

const byte A_INPUT = 7;
const byte B_INPUT = 6;
const byte RELAY   = 8;
const unsigned long IDLE_MS = 400;

byte lastA = 0;
byte lastB = 0;
unsigned long lastChangeMs = 0;
bool moving = false;

void setup() {
  Serial.begin(9600);
  pinMode(A_INPUT, INPUT);
  pinMode(B_INPUT, INPUT);
  pinMode(RELAY, OUTPUT);
  digitalWrite(RELAY, LOW);
  lastA = digitalRead(A_INPUT);
  lastB = digitalRead(B_INPUT);
}

void loop() {
  byte a = digitalRead(A_INPUT);
  byte b = digitalRead(B_INPUT);
  unsigned long now = millis();

  if (a != lastA || b != lastB) {
    lastChangeMs = now;
    if (!moving) {
      moving = true;
      digitalWrite(RELAY, HIGH);
      Serial.println("move");
    }
  } else if (moving && now - lastChangeMs >= IDLE_MS) {
    moving = false;
    digitalWrite(RELAY, LOW);
    Serial.println("notmove");
  }

  lastA = a;
  lastB = b;
}
