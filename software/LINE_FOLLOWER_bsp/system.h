/*
 * system.h - SOPC Builder system and BSP software package information
 *
 * Machine generated for CPU 'nios2_gen2' in SOPC Builder design 'nios_system'
 * SOPC Builder design path: ../../nios_system.sopcinfo
 *
 * Generated: Tue Jun 21 17:28:25 CST 2016
 */

/*
 * DO NOT MODIFY THIS FILE
 *
 * Changing this file will have subtle consequences
 * which will almost certainly lead to a nonfunctioning
 * system. If you do modify this file, be aware that your
 * changes will be overwritten and lost when this file
 * is generated again.
 *
 * DO NOT MODIFY THIS FILE
 */

/*
 * License Agreement
 *
 * Copyright (c) 2008
 * Altera Corporation, San Jose, California, USA.
 * All rights reserved.
 *
 * Permission is hereby granted, free of charge, to any person obtaining a
 * copy of this software and associated documentation files (the "Software"),
 * to deal in the Software without restriction, including without limitation
 * the rights to use, copy, modify, merge, publish, distribute, sublicense,
 * and/or sell copies of the Software, and to permit persons to whom the
 * Software is furnished to do so, subject to the following conditions:
 *
 * The above copyright notice and this permission notice shall be included in
 * all copies or substantial portions of the Software.
 *
 * THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
 * IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
 * FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
 * AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
 * LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
 * FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER
 * DEALINGS IN THE SOFTWARE.
 *
 * This agreement shall be governed in all respects by the laws of the State
 * of California and by the laws of the United States of America.
 */

#ifndef __SYSTEM_H_
#define __SYSTEM_H_

/* Include definitions from linker script generator */
#include "linker.h"


/*
 * CPU configuration
 *
 */

#define ALT_CPU_ARCHITECTURE "altera_nios2_gen2"
#define ALT_CPU_BIG_ENDIAN 0
#define ALT_CPU_BREAK_ADDR 0x01020820
#define ALT_CPU_CPU_ARCH_NIOS2_R1
#define ALT_CPU_CPU_FREQ 100000000u
#define ALT_CPU_CPU_ID_SIZE 1
#define ALT_CPU_CPU_ID_VALUE 0x00000000
#define ALT_CPU_CPU_IMPLEMENTATION "fast"
#define ALT_CPU_DATA_ADDR_WIDTH 0x19
#define ALT_CPU_DCACHE_BYPASS_MASK 0x80000000
#define ALT_CPU_DCACHE_LINE_SIZE 32
#define ALT_CPU_DCACHE_LINE_SIZE_LOG2 5
#define ALT_CPU_DCACHE_SIZE 2048
#define ALT_CPU_EXCEPTION_ADDR 0x01010020
#define ALT_CPU_FLASH_ACCELERATOR_LINES 0
#define ALT_CPU_FLASH_ACCELERATOR_LINE_SIZE 0
#define ALT_CPU_FLUSHDA_SUPPORTED
#define ALT_CPU_FREQ 100000000
#define ALT_CPU_HARDWARE_DIVIDE_PRESENT 0
#define ALT_CPU_HARDWARE_MULTIPLY_PRESENT 1
#define ALT_CPU_HARDWARE_MULX_PRESENT 0
#define ALT_CPU_HAS_DEBUG_CORE 1
#define ALT_CPU_HAS_DEBUG_STUB
#define ALT_CPU_HAS_EXTRA_EXCEPTION_INFO
#define ALT_CPU_HAS_ILLEGAL_INSTRUCTION_EXCEPTION
#define ALT_CPU_HAS_JMPI_INSTRUCTION
#define ALT_CPU_ICACHE_LINE_SIZE 32
#define ALT_CPU_ICACHE_LINE_SIZE_LOG2 5
#define ALT_CPU_ICACHE_SIZE 4096
#define ALT_CPU_INITDA_SUPPORTED
#define ALT_CPU_INST_ADDR_WIDTH 0x19
#define ALT_CPU_NAME "nios2_gen2"
#define ALT_CPU_NUM_OF_SHADOW_REG_SETS 0
#define ALT_CPU_OCI_VERSION 1
#define ALT_CPU_RESET_ADDR 0x01010000


/*
 * CPU configuration (with legacy prefix - don't use these anymore)
 *
 */

#define NIOS2_BIG_ENDIAN 0
#define NIOS2_BREAK_ADDR 0x01020820
#define NIOS2_CPU_ARCH_NIOS2_R1
#define NIOS2_CPU_FREQ 100000000u
#define NIOS2_CPU_ID_SIZE 1
#define NIOS2_CPU_ID_VALUE 0x00000000
#define NIOS2_CPU_IMPLEMENTATION "fast"
#define NIOS2_DATA_ADDR_WIDTH 0x19
#define NIOS2_DCACHE_BYPASS_MASK 0x80000000
#define NIOS2_DCACHE_LINE_SIZE 32
#define NIOS2_DCACHE_LINE_SIZE_LOG2 5
#define NIOS2_DCACHE_SIZE 2048
#define NIOS2_EXCEPTION_ADDR 0x01010020
#define NIOS2_FLASH_ACCELERATOR_LINES 0
#define NIOS2_FLASH_ACCELERATOR_LINE_SIZE 0
#define NIOS2_FLUSHDA_SUPPORTED
#define NIOS2_HARDWARE_DIVIDE_PRESENT 0
#define NIOS2_HARDWARE_MULTIPLY_PRESENT 1
#define NIOS2_HARDWARE_MULX_PRESENT 0
#define NIOS2_HAS_DEBUG_CORE 1
#define NIOS2_HAS_DEBUG_STUB
#define NIOS2_HAS_EXTRA_EXCEPTION_INFO
#define NIOS2_HAS_ILLEGAL_INSTRUCTION_EXCEPTION
#define NIOS2_HAS_JMPI_INSTRUCTION
#define NIOS2_ICACHE_LINE_SIZE 32
#define NIOS2_ICACHE_LINE_SIZE_LOG2 5
#define NIOS2_ICACHE_SIZE 4096
#define NIOS2_INITDA_SUPPORTED
#define NIOS2_INST_ADDR_WIDTH 0x19
#define NIOS2_NUM_OF_SHADOW_REG_SETS 0
#define NIOS2_OCI_VERSION 1
#define NIOS2_RESET_ADDR 0x01010000


/*
 * Define for each module class mastered by the CPU
 *
 */

#define __ALTERA_AVALON_JTAG_UART
#define __ALTERA_AVALON_ONCHIP_MEMORY2
#define __ALTERA_AVALON_PIO
#define __ALTERA_AVALON_SYSID_QSYS
#define __ALTERA_AVALON_TIMER
#define __ALTERA_AVALON_UART
#define __ALTERA_NIOS2_GEN2
#define __ALTPLL
#define __TERASIC_DC_MOTOR_PWM
#define __TERASIC_IRM
#define __TERASIC_LTC2308


/*
 * System configuration
 *
 */

#define ALT_DEVICE_FAMILY "Cyclone IV E"
#define ALT_ENHANCED_INTERRUPT_API_PRESENT
#define ALT_IRQ_BASE NULL
#define ALT_LOG_PORT "/dev/null"
#define ALT_LOG_PORT_BASE 0x0
#define ALT_LOG_PORT_DEV null
#define ALT_LOG_PORT_TYPE ""
#define ALT_NUM_EXTERNAL_INTERRUPT_CONTROLLERS 0
#define ALT_NUM_INTERNAL_INTERRUPT_CONTROLLERS 1
#define ALT_NUM_INTERRUPT_CONTROLLERS 1
#define ALT_STDERR "/dev/jtag_uart"
#define ALT_STDERR_BASE 0x1021010
#define ALT_STDERR_DEV jtag_uart
#define ALT_STDERR_IS_JTAG_UART
#define ALT_STDERR_PRESENT
#define ALT_STDERR_TYPE "altera_avalon_jtag_uart"
#define ALT_STDIN "/dev/jtag_uart"
#define ALT_STDIN_BASE 0x1021010
#define ALT_STDIN_DEV jtag_uart
#define ALT_STDIN_IS_JTAG_UART
#define ALT_STDIN_PRESENT
#define ALT_STDIN_TYPE "altera_avalon_jtag_uart"
#define ALT_STDOUT "/dev/jtag_uart"
#define ALT_STDOUT_BASE 0x1021010
#define ALT_STDOUT_DEV jtag_uart
#define ALT_STDOUT_IS_JTAG_UART
#define ALT_STDOUT_PRESENT
#define ALT_STDOUT_TYPE "altera_avalon_jtag_uart"
#define ALT_SYSTEM_NAME "nios_system"


/*
 * adc_ltc2308 configuration
 *
 */

#define ADC_LTC2308_BASE 0x0
#define ADC_LTC2308_IRQ -1
#define ADC_LTC2308_IRQ_INTERRUPT_CONTROLLER_ID -1
#define ADC_LTC2308_NAME "/dev/adc_ltc2308"
#define ADC_LTC2308_SPAN 64
#define ADC_LTC2308_TYPE "TERASIC_LTC2308"
#define ALT_MODULE_CLASS_adc_ltc2308 TERASIC_LTC2308


/*
 * altpll_sys configuration
 *
 */

#define ALTPLL_SYS_BASE 0x1021000
#define ALTPLL_SYS_IRQ -1
#define ALTPLL_SYS_IRQ_INTERRUPT_CONTROLLER_ID -1
#define ALTPLL_SYS_NAME "/dev/altpll_sys"
#define ALTPLL_SYS_SPAN 16
#define ALTPLL_SYS_TYPE "altpll"
#define ALT_MODULE_CLASS_altpll_sys altpll


/*
 * buzzer configuration
 *
 */

#define ALT_MODULE_CLASS_buzzer altera_avalon_pio
#define BUZZER_BASE 0xb0
#define BUZZER_BIT_CLEARING_EDGE_REGISTER 0
#define BUZZER_BIT_MODIFYING_OUTPUT_REGISTER 0
#define BUZZER_CAPTURE 0
#define BUZZER_DATA_WIDTH 1
#define BUZZER_DO_TEST_BENCH_WIRING 0
#define BUZZER_DRIVEN_SIM_VALUE 0
#define BUZZER_EDGE_TYPE "NONE"
#define BUZZER_FREQ 20000000
#define BUZZER_HAS_IN 0
#define BUZZER_HAS_OUT 1
#define BUZZER_HAS_TRI 0
#define BUZZER_IRQ -1
#define BUZZER_IRQ_INTERRUPT_CONTROLLER_ID -1
#define BUZZER_IRQ_TYPE "NONE"
#define BUZZER_NAME "/dev/buzzer"
#define BUZZER_RESET_VALUE 0
#define BUZZER_SPAN 16
#define BUZZER_TYPE "altera_avalon_pio"


/*
 * dc_motor_left configuration
 *
 */

#define ALT_MODULE_CLASS_dc_motor_left TERASIC_DC_MOTOR_PWM
#define DC_MOTOR_LEFT_BASE 0x120
#define DC_MOTOR_LEFT_IRQ -1
#define DC_MOTOR_LEFT_IRQ_INTERRUPT_CONTROLLER_ID -1
#define DC_MOTOR_LEFT_NAME "/dev/dc_motor_left"
#define DC_MOTOR_LEFT_SPAN 16
#define DC_MOTOR_LEFT_TYPE "TERASIC_DC_MOTOR_PWM"


/*
 * dc_motor_right configuration
 *
 */

#define ALT_MODULE_CLASS_dc_motor_right TERASIC_DC_MOTOR_PWM
#define DC_MOTOR_RIGHT_BASE 0x110
#define DC_MOTOR_RIGHT_IRQ -1
#define DC_MOTOR_RIGHT_IRQ_INTERRUPT_CONTROLLER_ID -1
#define DC_MOTOR_RIGHT_NAME "/dev/dc_motor_right"
#define DC_MOTOR_RIGHT_SPAN 16
#define DC_MOTOR_RIGHT_TYPE "TERASIC_DC_MOTOR_PWM"


/*
 * hal configuration
 *
 */

#define ALT_INCLUDE_INSTRUCTION_RELATED_EXCEPTION_API
#define ALT_MAX_FD 32
#define ALT_SYS_CLK TIMER
#define ALT_TIMESTAMP_CLK none


/*
 * ir_led_on configuration
 *
 */

#define ALT_MODULE_CLASS_ir_led_on altera_avalon_pio
#define IR_LED_ON_BASE 0x90
#define IR_LED_ON_BIT_CLEARING_EDGE_REGISTER 0
#define IR_LED_ON_BIT_MODIFYING_OUTPUT_REGISTER 0
#define IR_LED_ON_CAPTURE 0
#define IR_LED_ON_DATA_WIDTH 1
#define IR_LED_ON_DO_TEST_BENCH_WIRING 0
#define IR_LED_ON_DRIVEN_SIM_VALUE 0
#define IR_LED_ON_EDGE_TYPE "NONE"
#define IR_LED_ON_FREQ 20000000
#define IR_LED_ON_HAS_IN 0
#define IR_LED_ON_HAS_OUT 1
#define IR_LED_ON_HAS_TRI 0
#define IR_LED_ON_IRQ -1
#define IR_LED_ON_IRQ_INTERRUPT_CONTROLLER_ID -1
#define IR_LED_ON_IRQ_TYPE "NONE"
#define IR_LED_ON_NAME "/dev/ir_led_on"
#define IR_LED_ON_RESET_VALUE 0
#define IR_LED_ON_SPAN 16
#define IR_LED_ON_TYPE "altera_avalon_pio"


/*
 * ir_rx configuration
 *
 */

#define ALT_MODULE_CLASS_ir_rx TERASIC_IRM
#define IR_RX_BASE 0x1021018
#define IR_RX_IRQ 3
#define IR_RX_IRQ_INTERRUPT_CONTROLLER_ID 0
#define IR_RX_NAME "/dev/ir_rx"
#define IR_RX_SPAN 4
#define IR_RX_TYPE "TERASIC_IRM"


/*
 * jtag_uart configuration
 *
 */

#define ALT_MODULE_CLASS_jtag_uart altera_avalon_jtag_uart
#define JTAG_UART_BASE 0x1021010
#define JTAG_UART_IRQ 2
#define JTAG_UART_IRQ_INTERRUPT_CONTROLLER_ID 0
#define JTAG_UART_NAME "/dev/jtag_uart"
#define JTAG_UART_READ_DEPTH 64
#define JTAG_UART_READ_THRESHOLD 8
#define JTAG_UART_SPAN 8
#define JTAG_UART_TYPE "altera_avalon_jtag_uart"
#define JTAG_UART_WRITE_DEPTH 64
#define JTAG_UART_WRITE_THRESHOLD 8


/*
 * key configuration
 *
 */

#define ALT_MODULE_CLASS_key altera_avalon_pio
#define KEY_BASE 0xa0
#define KEY_BIT_CLEARING_EDGE_REGISTER 0
#define KEY_BIT_MODIFYING_OUTPUT_REGISTER 0
#define KEY_CAPTURE 0
#define KEY_DATA_WIDTH 2
#define KEY_DO_TEST_BENCH_WIRING 0
#define KEY_DRIVEN_SIM_VALUE 0
#define KEY_EDGE_TYPE "NONE"
#define KEY_FREQ 20000000
#define KEY_HAS_IN 1
#define KEY_HAS_OUT 0
#define KEY_HAS_TRI 0
#define KEY_IRQ -1
#define KEY_IRQ_INTERRUPT_CONTROLLER_ID -1
#define KEY_IRQ_TYPE "NONE"
#define KEY_NAME "/dev/key"
#define KEY_RESET_VALUE 0
#define KEY_SPAN 16
#define KEY_TYPE "altera_avalon_pio"


/*
 * led configuration
 *
 */

#define ALT_MODULE_CLASS_led altera_avalon_pio
#define LED_BASE 0xf0
#define LED_BIT_CLEARING_EDGE_REGISTER 0
#define LED_BIT_MODIFYING_OUTPUT_REGISTER 0
#define LED_CAPTURE 0
#define LED_DATA_WIDTH 8
#define LED_DO_TEST_BENCH_WIRING 0
#define LED_DRIVEN_SIM_VALUE 0
#define LED_EDGE_TYPE "NONE"
#define LED_FREQ 20000000
#define LED_HAS_IN 0
#define LED_HAS_OUT 1
#define LED_HAS_TRI 0
#define LED_IRQ -1
#define LED_IRQ_INTERRUPT_CONTROLLER_ID -1
#define LED_IRQ_TYPE "NONE"
#define LED_NAME "/dev/led"
#define LED_RESET_VALUE 0
#define LED_SPAN 16
#define LED_TYPE "altera_avalon_pio"


/*
 * light_left configuration
 *
 */

#define ALT_MODULE_CLASS_light_left altera_avalon_pio
#define LIGHT_LEFT_BASE 0xd0
#define LIGHT_LEFT_BIT_CLEARING_EDGE_REGISTER 0
#define LIGHT_LEFT_BIT_MODIFYING_OUTPUT_REGISTER 0
#define LIGHT_LEFT_CAPTURE 0
#define LIGHT_LEFT_DATA_WIDTH 1
#define LIGHT_LEFT_DO_TEST_BENCH_WIRING 0
#define LIGHT_LEFT_DRIVEN_SIM_VALUE 0
#define LIGHT_LEFT_EDGE_TYPE "NONE"
#define LIGHT_LEFT_FREQ 20000000
#define LIGHT_LEFT_HAS_IN 0
#define LIGHT_LEFT_HAS_OUT 1
#define LIGHT_LEFT_HAS_TRI 0
#define LIGHT_LEFT_IRQ -1
#define LIGHT_LEFT_IRQ_INTERRUPT_CONTROLLER_ID -1
#define LIGHT_LEFT_IRQ_TYPE "NONE"
#define LIGHT_LEFT_NAME "/dev/light_left"
#define LIGHT_LEFT_RESET_VALUE 0
#define LIGHT_LEFT_SPAN 16
#define LIGHT_LEFT_TYPE "altera_avalon_pio"


/*
 * light_right configuration
 *
 */

#define ALT_MODULE_CLASS_light_right altera_avalon_pio
#define LIGHT_RIGHT_BASE 0xc0
#define LIGHT_RIGHT_BIT_CLEARING_EDGE_REGISTER 0
#define LIGHT_RIGHT_BIT_MODIFYING_OUTPUT_REGISTER 0
#define LIGHT_RIGHT_CAPTURE 0
#define LIGHT_RIGHT_DATA_WIDTH 1
#define LIGHT_RIGHT_DO_TEST_BENCH_WIRING 0
#define LIGHT_RIGHT_DRIVEN_SIM_VALUE 0
#define LIGHT_RIGHT_EDGE_TYPE "NONE"
#define LIGHT_RIGHT_FREQ 20000000
#define LIGHT_RIGHT_HAS_IN 0
#define LIGHT_RIGHT_HAS_OUT 1
#define LIGHT_RIGHT_HAS_TRI 0
#define LIGHT_RIGHT_IRQ -1
#define LIGHT_RIGHT_IRQ_INTERRUPT_CONTROLLER_ID -1
#define LIGHT_RIGHT_IRQ_TYPE "NONE"
#define LIGHT_RIGHT_NAME "/dev/light_right"
#define LIGHT_RIGHT_RESET_VALUE 0
#define LIGHT_RIGHT_SPAN 16
#define LIGHT_RIGHT_TYPE "altera_avalon_pio"


/*
 * onchip_memory configuration
 *
 */

#define ALT_MODULE_CLASS_onchip_memory altera_avalon_onchip_memory2
#define ONCHIP_MEMORY_ALLOW_IN_SYSTEM_MEMORY_CONTENT_EDITOR 0
#define ONCHIP_MEMORY_ALLOW_MRAM_SIM_CONTENTS_ONLY_FILE 0
#define ONCHIP_MEMORY_BASE 0x1010000
#define ONCHIP_MEMORY_CONTENTS_INFO ""
#define ONCHIP_MEMORY_DUAL_PORT 0
#define ONCHIP_MEMORY_GUI_RAM_BLOCK_TYPE "AUTO"
#define ONCHIP_MEMORY_INIT_CONTENTS_FILE "nios_system_onchip_memory"
#define ONCHIP_MEMORY_INIT_MEM_CONTENT 1
#define ONCHIP_MEMORY_INSTANCE_ID "NONE"
#define ONCHIP_MEMORY_IRQ -1
#define ONCHIP_MEMORY_IRQ_INTERRUPT_CONTROLLER_ID -1
#define ONCHIP_MEMORY_NAME "/dev/onchip_memory"
#define ONCHIP_MEMORY_NON_DEFAULT_INIT_FILE_ENABLED 0
#define ONCHIP_MEMORY_RAM_BLOCK_TYPE "AUTO"
#define ONCHIP_MEMORY_READ_DURING_WRITE_MODE "DONT_CARE"
#define ONCHIP_MEMORY_SINGLE_CLOCK_OP 0
#define ONCHIP_MEMORY_SIZE_MULTIPLE 1
#define ONCHIP_MEMORY_SIZE_VALUE 49000
#define ONCHIP_MEMORY_SPAN 49000
#define ONCHIP_MEMORY_TYPE "altera_avalon_onchip_memory2"
#define ONCHIP_MEMORY_WRITABLE 1


/*
 * scd_3v3_poweron_n configuration
 *
 */

#define ALT_MODULE_CLASS_scd_3v3_poweron_n altera_avalon_pio
#define SCD_3V3_POWERON_N_BASE 0x80
#define SCD_3V3_POWERON_N_BIT_CLEARING_EDGE_REGISTER 0
#define SCD_3V3_POWERON_N_BIT_MODIFYING_OUTPUT_REGISTER 0
#define SCD_3V3_POWERON_N_CAPTURE 0
#define SCD_3V3_POWERON_N_DATA_WIDTH 1
#define SCD_3V3_POWERON_N_DO_TEST_BENCH_WIRING 0
#define SCD_3V3_POWERON_N_DRIVEN_SIM_VALUE 0
#define SCD_3V3_POWERON_N_EDGE_TYPE "NONE"
#define SCD_3V3_POWERON_N_FREQ 20000000
#define SCD_3V3_POWERON_N_HAS_IN 0
#define SCD_3V3_POWERON_N_HAS_OUT 1
#define SCD_3V3_POWERON_N_HAS_TRI 0
#define SCD_3V3_POWERON_N_IRQ -1
#define SCD_3V3_POWERON_N_IRQ_INTERRUPT_CONTROLLER_ID -1
#define SCD_3V3_POWERON_N_IRQ_TYPE "NONE"
#define SCD_3V3_POWERON_N_NAME "/dev/scd_3v3_poweron_n"
#define SCD_3V3_POWERON_N_RESET_VALUE 1
#define SCD_3V3_POWERON_N_SPAN 16
#define SCD_3V3_POWERON_N_TYPE "altera_avalon_pio"


/*
 * switch configuration
 *
 */

#define ALT_MODULE_CLASS_switch altera_avalon_pio
#define SWITCH_BASE 0xe0
#define SWITCH_BIT_CLEARING_EDGE_REGISTER 0
#define SWITCH_BIT_MODIFYING_OUTPUT_REGISTER 0
#define SWITCH_CAPTURE 0
#define SWITCH_DATA_WIDTH 4
#define SWITCH_DO_TEST_BENCH_WIRING 0
#define SWITCH_DRIVEN_SIM_VALUE 0
#define SWITCH_EDGE_TYPE "NONE"
#define SWITCH_FREQ 20000000
#define SWITCH_HAS_IN 1
#define SWITCH_HAS_OUT 0
#define SWITCH_HAS_TRI 0
#define SWITCH_IRQ -1
#define SWITCH_IRQ_INTERRUPT_CONTROLLER_ID -1
#define SWITCH_IRQ_TYPE "NONE"
#define SWITCH_NAME "/dev/switch"
#define SWITCH_RESET_VALUE 0
#define SWITCH_SPAN 16
#define SWITCH_TYPE "altera_avalon_pio"


/*
 * sysid_qsys configuration
 *
 */

#define ALT_MODULE_CLASS_sysid_qsys altera_avalon_sysid_qsys
#define SYSID_QSYS_BASE 0x130
#define SYSID_QSYS_ID 0
#define SYSID_QSYS_IRQ -1
#define SYSID_QSYS_IRQ_INTERRUPT_CONTROLLER_ID -1
#define SYSID_QSYS_NAME "/dev/sysid_qsys"
#define SYSID_QSYS_SPAN 8
#define SYSID_QSYS_TIMESTAMP 1466501050
#define SYSID_QSYS_TYPE "altera_avalon_sysid_qsys"


/*
 * timer configuration
 *
 */

#define ALT_MODULE_CLASS_timer altera_avalon_timer
#define TIMER_ALWAYS_RUN 0
#define TIMER_BASE 0x60
#define TIMER_COUNTER_SIZE 32
#define TIMER_FIXED_PERIOD 0
#define TIMER_FREQ 20000000
#define TIMER_IRQ 1
#define TIMER_IRQ_INTERRUPT_CONTROLLER_ID 0
#define TIMER_LOAD_VALUE 19999
#define TIMER_MULT 0.001
#define TIMER_NAME "/dev/timer"
#define TIMER_PERIOD 1
#define TIMER_PERIOD_UNITS "ms"
#define TIMER_RESET_OUTPUT 0
#define TIMER_SNAPSHOT 1
#define TIMER_SPAN 32
#define TIMER_TICKS_PER_SEC 1000
#define TIMER_TIMEOUT_PULSE_OUTPUT 0
#define TIMER_TYPE "altera_avalon_timer"


/*
 * tmd_status configuration
 *
 */

#define ALT_MODULE_CLASS_tmd_status altera_avalon_pio
#define TMD_STATUS_BASE 0x100
#define TMD_STATUS_BIT_CLEARING_EDGE_REGISTER 0
#define TMD_STATUS_BIT_MODIFYING_OUTPUT_REGISTER 0
#define TMD_STATUS_CAPTURE 0
#define TMD_STATUS_DATA_WIDTH 1
#define TMD_STATUS_DO_TEST_BENCH_WIRING 0
#define TMD_STATUS_DRIVEN_SIM_VALUE 0
#define TMD_STATUS_EDGE_TYPE "NONE"
#define TMD_STATUS_FREQ 20000000
#define TMD_STATUS_HAS_IN 1
#define TMD_STATUS_HAS_OUT 0
#define TMD_STATUS_HAS_TRI 0
#define TMD_STATUS_IRQ -1
#define TMD_STATUS_IRQ_INTERRUPT_CONTROLLER_ID -1
#define TMD_STATUS_IRQ_TYPE "NONE"
#define TMD_STATUS_NAME "/dev/tmd_status"
#define TMD_STATUS_RESET_VALUE 0
#define TMD_STATUS_SPAN 16
#define TMD_STATUS_TYPE "altera_avalon_pio"


/*
 * uart configuration
 *
 */

#define ALT_MODULE_CLASS_uart altera_avalon_uart
#define UART_BASE 0x40
#define UART_BAUD 115200
#define UART_DATA_BITS 8
#define UART_FIXED_BAUD 1
#define UART_FREQ 20000000
#define UART_IRQ 0
#define UART_IRQ_INTERRUPT_CONTROLLER_ID 0
#define UART_NAME "/dev/uart"
#define UART_PARITY 'N'
#define UART_SIM_CHAR_STREAM ""
#define UART_SIM_TRUE_BAUD 0
#define UART_SPAN 32
#define UART_STOP_BITS 1
#define UART_SYNC_REG_DEPTH 2
#define UART_TYPE "altera_avalon_uart"
#define UART_USE_CTS_RTS 1
#define UART_USE_EOP_REGISTER 0

#endif /* __SYSTEM_H_ */
