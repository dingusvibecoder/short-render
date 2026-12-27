import React from 'react';
import {Composition} from 'remotion';
import {Alarm} from './alarm/Full';
export const Root: React.FC = () => <Composition id="Alarm" component={Alarm} width={1080} height={1920} fps={30} durationInFrames={1070} />;
