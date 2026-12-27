import React from 'react';
import {Composition} from 'remotion';
import {BattVid} from './batt/Full';
export const Root: React.FC = () => <Composition id="BattVid" component={BattVid} width={1080} height={1920} fps={30} durationInFrames={462} />;
