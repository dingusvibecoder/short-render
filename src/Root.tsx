import React from 'react';
import {Composition} from 'remotion';
import {ExQuicksand} from './ex-quicksand/Full';
export const Root: React.FC = () => <Composition id="ExQuicksand" component={ExQuicksand} width={1080} height={1920} fps={30} durationInFrames={1122} />;
