
#include <stdio.h>
#include <math.h>
#include <stdarg.h>
#include <unistd.h>
#include <stdio.h>
#include "terasic_includes.h"
#include "Motor.h"
#include "Car.h"
#include "Sensor.h"
#include "IrRx.h"
#include "SimpleNN.h"

// threshold for exception case
#define BLACK_THRESHOLD  2800
#define WHITE_THRESHOLD  700

#define TYPE_NEW

#define xSHOW_LOG


int myprintf(char *fmt, ...);

#ifdef SHOW_LOG
static char sprint_buf[1024];
int myprintf(char *fmt, ...)
{
  va_list args;
  int n;
  va_start(args, fmt);
  n = vsprintf(sprint_buf, fmt, args);
  va_end(args);
  write(1, sprint_buf, n);
  return n;
}
#else
int myprintf(char *fmt, ...){
  return 0;
}

#endif

void ShowPowerStatus(alt_u16 mV){
  alt_u8 LedMask;
  const int nBaseVol = 3800; // mV

  if (mV < nBaseVol)
    LedMask = 0x00;
  else
    LedMask = ((alt_u32)0x00FFFFFF << (int)((mV - nBaseVol)/100)) >> 24;

  IOWR(LED_BASE, 0x00, LedMask); // led is high-active
}

bool StartButton()
{
  bool bStart = false;
  alt_u32 Value;
  Value = IORD(KEY_BASE,0);
  if (Value != 0x03)
    bStart = true;

  return bStart;
}

void ShowSensorStatus(alt_u16 szAdc[SENSOR_NUM])
{
  int i;
  alt_u32 LedMask=0x00, LedBitMask=0x80;

  for(i=0;i<SENSOR_NUM;i++){
    if (szAdc[i] >= 2000)
      LedMask |= LedBitMask;
    LedBitMask >>= 1;
  }
  IOWR(LED_BASE, 0x00, LedMask);
}

void LightOn(bool bEnableLeft, bool bEnableRight){
  IOWR(LIGHT_LEFT_BASE, 0x00, bEnableLeft?0x01:0x00);
  IOWR(LIGHT_RIGHT_BASE, 0x00, bEnableRight?0x01:0x00);
}

void BuzzerOn(bool bEnable){
  IOWR(BUZZER_BASE, 0x00, bEnable?0x01:0x00);
}

void Welcome(CCar &Car){
  int i;
  const int nSpeed = 10;

  Car.Stop();
  Car.SetSpeed(nSpeed);

  for(i=0;i<2;i++){
    // FF
    Car.SetSpeed(nSpeed);
    Car.Start();


    // light on
    LightOn(true, true);

    // beep off
    BuzzerOn(false);

    usleep(50*1000);
    Car.Stop();

    ///////////////////////

    Car.SetSpeed(-nSpeed);
    Car.Start();

    // light off
    LightOn(false, false);

    // beep on
    //BuzzerOn(true);

    usleep(50*1000);
    Car.Stop();

  }
  // beep off
  BuzzerOn(false);

}

bool IsBuzzerLightEnable(void){
  bool bEnable = false;

  // SW3 up to enable
  if (IORD(SWITCH_BASE,0x00) & 0x01)
    bEnable = true;
  return bEnable;
}

bool HandleIR(CCar &Car, CIrRx &IR){
  bool bStop = true;
  alt_u32 Command;
  static int nSpeed = 50;
  static bool bLedOn = true;
  static int nBeepOnCnt = 0;
  static int nLedOnCnt = 0;
  const int nMaxCnt = 1500;

  if (nBeepOnCnt > 0){
    nBeepOnCnt--;
    if (nBeepOnCnt == 0)
      BuzzerOn(false);
  }

  if (nLedOnCnt > 0){
    nLedOnCnt--;
    if (nLedOnCnt == 0)
      LightOn(false, false);
  }

  if (!IR.IsEmpty()){
    Command = IR.Pop();
    switch(Command){
    case CIrRx::IR_PLAY_PAUSE:
      bStop = false;
      IR.Clear();
      BuzzerOn(false);
      break;
    case CIrRx::IR_CH_UP:
    case CIrRx::IR_VOL_UP:
      Car.SetSpeed(nSpeed);
      Car.Start();
      break;
    case CIrRx::IR_CH_DOWN:
    case CIrRx::IR_VOL_DOWN:
      Car.SetSpeed(-nSpeed);
      Car.Start();
      break;
    case CIrRx::IR_ADJ_RIGHT:
      Car.SetSpeed(nSpeed, 0);
      Car.Start();
      break;
    case CIrRx::IR_ADJ_LEFT:
      Car.SetSpeed(0, nSpeed);
      Car.Start();
      break;
    case CIrRx::IR_POWER:
      Car.Stop();
      break;
    case CIrRx::IR_NUM_0:
      nSpeed = 10;
      Car.SetSpeed(nSpeed, nSpeed);
      break;
    case CIrRx::IR_NUM_1:
      nSpeed = 20;
      Car.SetSpeed(nSpeed, nSpeed);
      break;
    case CIrRx::IR_NUM_2:
      nSpeed = 30;
      Car.SetSpeed(nSpeed, nSpeed);
      break;
    case CIrRx::IR_NUM_3:
      nSpeed = 40;
      Car.SetSpeed(nSpeed, nSpeed);
      break;
    case CIrRx::IR_NUM_4:
      nSpeed = 50;
      Car.SetSpeed(nSpeed, nSpeed);
      break;
    case CIrRx::IR_NUM_5:
      nSpeed = 60;
      Car.SetSpeed(nSpeed, nSpeed);
      break;
    case CIrRx::IR_NUM_6:
      nSpeed = 70;
      Car.SetSpeed(nSpeed, nSpeed);
      break;
    case CIrRx::IR_NUM_7:
      nSpeed = 80;
      Car.SetSpeed(nSpeed, nSpeed);
      break;
    case CIrRx::IR_NUM_8:
      nSpeed = 90;
      Car.SetSpeed(nSpeed, nSpeed);
      break;
    case CIrRx::IR_NUM_9:
      nSpeed = 100;
      Car.SetSpeed(nSpeed, nSpeed);
      break;
    case CIrRx::IR_NUM_A:
      BuzzerOn(true);
      nBeepOnCnt = nMaxCnt;
      break;
    case CIrRx::IR_NUM_B:
      LightOn(bLedOn, bLedOn);
      bLedOn = bLedOn?false:true;
      break;
    case CIrRx::IR_NUM_C:
      LightOn(true, true);
      BuzzerOn(true);
      nBeepOnCnt = nMaxCnt;
      nLedOnCnt = nMaxCnt;
      break;
    }
    IR.Clear();
  }

  return bStop;
}

void SensorBoardEnable(bool bEnable){
  IOWR(IR_LED_ON_BASE, 0x00, bEnable?0x01:0x00); // enable sensor board IR, high-active
}

int main()
{
  const alt_u32 nInterationInterval = alt_ticks_per_second()/100;
  alt_u32 nNextStartTime = 0;
  alt_u16 szAdcNow[SENSOR_NUM];
  alt_u16 mV;

  CCar     Car(DC_MOTOR_LEFT_BASE, DC_MOTOR_RIGHT_BASE);
  CSensor   Sensor;
  CIrRx     IR(IR_RX_BASE, IR_RX_IRQ, IR_RX_IRQ_INTERRUPT_CONTROLLER_ID);

  // enable hardware
  IOWR(SCD_3V3_POWERON_N_BASE, 0x00, 0x00); // enable daughter card 3.3V, low-active
  SensorBoardEnable(true);

  Welcome(Car);
  Car.Stop();

  // show battery power
  Sensor.ReadInputPower(&mV);
  ShowPowerStatus(mV);
  usleep(2*1000*1000); // wait 2 second

  // NN
  //float n00[] = {0.0f, 0.0f, 0.0f, 0.9f, 0.4f, 0.2f, 0.1f, -0.6f};
  //float n01[] = {0.1f, 0.2f, 0.4f, 0.9f, 0.0f, 0.0f, 0.0f, -0.6f};
  //float* layer0[] = {n00, n01};

  //float** weights_tmp[] = {layer0};
  //float*** weights = weights_tmp;
  //SimpleNN nn(1, 7, 32, 2, weights);

  while(1){
    // wait next sampling time
    if (alt_nticks() < nNextStartTime){
      while(alt_nticks() < nNextStartTime);
      nNextStartTime += nInterationInterval;
    }else{
      nNextStartTime = alt_nticks() + nInterationInterval;
    }

    Sensor.ReadLineSenor(szAdcNow);
    ShowSensorStatus(szAdcNow);

    // stop check
    bool stop = true;
    for(unsigned int i=0; i<SENSOR_NUM; ++i){
      //printf("Sensor %i: %i", i, szAdcNow[i]);
      if(szAdcNow[i] < BLACK_THRESHOLD){
        stop = false;
        break;
      }
    }
    if(stop){
      Car.Stop();
    }else if(StartButton()){
      Car.Start();
    }

    // apply PID result to motor
    //res[0], res[1] = nn(szAdcNow); 
    float res[2] = {-100.0, 100.0};
    Car.SetSpeed(100.0*res[0], 100.0*res[1]);
  }
  return 0;
}
