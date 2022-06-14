/*
 * Car.cpp
 *
 *  Created on: 2016/3/15
 *      Author: User
 */

#include "Car.h"
#include <stdio.h>

#define BOUND(x, mini_value, maxi_value)  (   ((x) < mini_value)?(mini_value):(((x) > maxi_value)?maxi_value:(x))   )

CCar::CCar(int MotorL_BaseAddress, int MotorR_BaseAddress):
	m_MotorL(MotorL_BaseAddress),
	m_MotorR(MotorR_BaseAddress),
	m_SpeedL(0),
	m_SpeedR(0),
	m_bIsStarted(false){

	// TODO Auto-generated constructor stub
	Stop();

}

CCar::~CCar() {
	// TODO Auto-generated destructor stub
	Stop();
}

void CCar::Start(void) {
	// TODO Auto-generated destructor stub
	m_MotorL.Start();
	m_MotorR.Start();
	m_bIsStarted = true;
}

void CCar::Stop() {
	// TODO Auto-generated destructor stub
	m_MotorL.Stop();
	m_MotorR.Stop();
	m_bIsStarted = false;
}

void CCar::Pause() {
	// TODO Auto-generated destructor stub
	SetSpeed(0);
}

void CCar::Resume() {
	// TODO Auto-generated destructor stub
	SetSpeed(m_SpeedL, m_SpeedR);
}


void CCar::SetSpeed(float SpeedL, float SpeedR){

	m_SpeedL = BOUND(SpeedL, -100, 100);
	m_SpeedR = BOUND(SpeedR, -100, 100);

	m_MotorL.SetSpeed(m_SpeedL);
	m_MotorR.SetSpeed(m_SpeedR);

}


void CCar::SetSpeed(float Speed){
	SetSpeed(Speed, Speed);

}



bool CCar::IsStarted(void){
	return m_bIsStarted;
}


void CCar::SetInputPower(alt_u16 mV){
	m_MotorL.SetInputPower(mV);
	m_MotorR.SetInputPower(mV);
}


