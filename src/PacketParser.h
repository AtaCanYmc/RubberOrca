#pragma once

#include <stddef.h>
#include <stdint.h>

void packetParser_init();
size_t packetParser_feed(const uint8_t* data, size_t len);
size_t packetParser_free();
void packetParser_process();

// True when a complete, valid `stop` frame is waiting in the queue
bool packetParser_stopQueued();
