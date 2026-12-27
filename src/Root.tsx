import React from 'react';
import {Composition} from 'remotion';
import {Beep} from './beep/Full';
export const Root: React.FC = () => <Composition id="Beep" component={Beep} width={1080} height={1920} fps={30} durationInFrames={468} />;
