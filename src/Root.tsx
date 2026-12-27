import React from 'react';
import {Composition} from 'remotion';
import {ExBattery} from './ex-battery/Full';
export const Root: React.FC = () => <Composition id="ExBattery" component={ExBattery} width={1080} height={1920} fps={30} durationInFrames={932} />;
