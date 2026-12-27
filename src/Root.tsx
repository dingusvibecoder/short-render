import React from 'react';
import {Composition} from 'remotion';
import {ExSink} from './ex-sink/Full';
export const Root: React.FC = () => <Composition id="ExSink" component={ExSink} width={1080} height={1920} fps={30} durationInFrames={1067} />;
