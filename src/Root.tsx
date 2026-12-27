import React from 'react';
import {Composition} from 'remotion';
import {Usb} from './usb/Full';
export const Root: React.FC = () => <Composition id="Usb" component={Usb} width={1080} height={1920} fps={30} durationInFrames={444} />;
