#pragma once

#include <stdbool.h>
#include <stdint.h>

void commandExecutor_init();
bool execute_command(const char* payload, uint8_t seq, bool ack = true);

// Stops the running command, macro, or script and releases held keys.
void command_stop();

// Polls for input and reports whether the running command must end.
bool command_should_stop();

// Waits like backend_delay_ms, but returns false early when a stop arrives.
bool command_wait(uint32_t ms);

void jiggler_set(bool active);
bool jiggler_get();
void jiggler_poll();
