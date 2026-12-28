import React from 'react';
import {Audio, staticFile} from 'remotion';
import {house} from '../explain/Builds';
export const BHouse = house.C;
export const BHouseSound: React.FC = () => <Audio src={staticFile('b-house.wav')} />;
export const N = house.N;
