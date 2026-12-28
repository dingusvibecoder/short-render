import React from 'react';
import {Audio, staticFile} from 'remotion';
import {phone} from '../explain/Builds';
export const BPhone = phone.C;
export const BPhoneSound: React.FC = () => <Audio src={staticFile('b-phone.wav')} />;
export const N = phone.N;
