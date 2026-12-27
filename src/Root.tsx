import React from 'react';
import {Composition} from 'remotion';
import {PrintVid} from './print/Full';
export const Root: React.FC = () => <Composition id="PrintVid" component={PrintVid} width={1080} height={1920} fps={30} durationInFrames={456} />;
