// Relay bench test: toggles the relay on pin 8 five times (100 ms on/off) in every
// loop, which works out to about 1 s per cycle, and prints "move" once per cycle.

const byte RELAY = 8;

void setup() {
  Serial.begin(9600);
  pinMode(RELAY, OUTPUT);
  digitalWrite(RELAY, LOW);
}

void loop() {
  Serial.println("move");
  for (int i = 0; i < 5; i++) {
    digitalWrite(RELAY, HIGH);
    delay(100);
    digitalWrite(RELAY, LOW);
    delay(100);
  }
}
