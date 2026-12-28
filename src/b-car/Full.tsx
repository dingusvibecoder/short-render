import React from 'react';
import {Audio, staticFile} from 'remotion';
import {car} from '../explain/Builds';
export const BCar = car.C;
export const BCarSound: React.FC = () => <Audio src={staticFile('b-car.wav')} />;
export const N = car.N;
