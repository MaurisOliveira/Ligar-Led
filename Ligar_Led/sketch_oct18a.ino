#include <SoftwareSerial.h>

#define pinLed 13

void setup() {
  // put your setup code here, to run once:
  pinMode(pinLed, OUTPUT);
  Serial.begin(9600);
  Serial.println("Arduino pronto!");

}

void loop() {
  // put your main code here, to run repeatedly:
  if(Serial.available()) {
    char comando = Serial.read();
    if (comando == 'L') {
      digitalWrite(pinLed, HIGH);
      Serial.println("LED Ligado!");
    } else if (comando == 'D') {
      digitalWrite(pinLed, LOW);
      Serial.println("LED desligado!");
    } else {
      Serial.println("Comando desconhecido.");
    }
  }

}
