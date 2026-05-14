char val;
void setup() {
 pinMode(8, OUTPUT); // Set pin 8 as output
 Serial.begin(9600);
 digitalWrite(8, HIGH);
}
void loop()
{
if(Serial.available())
{
  val Serial.read();
  Serial.println(val);
}
if(val == '1')
{
  digitalWrite(8, LOW);
}
else if(val == '2')
{
  digitalWrite(8, HIGH);
}
}