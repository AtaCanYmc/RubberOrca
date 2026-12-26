#ifdef ARDUINO_ARCH_ESP32

#include "Backend.h"
#include "BleTransport.h"
#include "CommandExecutor.h"
#include "PacketParser.h"
#include "WifiWorkstation.h"
#include <Arduino.h>

// Commands poll the transports while they run, which adds to the deepest macro call stack
SET_LOOP_TASK_STACK_SIZE(16 * 1024);

void esp32Backend_init();
void esp32Backend_updateStatusLed(bool bleConnected, bool jigglerActive);

void setup() {
  Serial.begin(115200);
  esp32Backend_init();
  packetParser_init();
  commandExecutor_init();
  esp32Backend_updateStatusLed(false, false);
  backend_send_text("RubberOrca ready\n");
}

void loop() {
  backend_poll_input();
  packetParser_process();
  jiggler_poll();
#ifdef RO_ENABLE_WIFI_WORKSTATION
  wifiWorkstation_poll();
#endif
  esp32Backend_updateStatusLed(bleTransport_isConnected(), jiggler_get());
  delay(1);
}

#endif  // ARDUINO_ARCH_ESP32
