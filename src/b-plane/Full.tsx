import React from 'react';
import {Audio, staticFile} from 'remotion';
import {plane} from '../explain/Builds';
export const BPlane = plane.C;
export const BPlaneSound: React.FC = () => <Audio src={staticFile('b-plane.wav')} />;
export const N = plane.N;
