import React from 'react';
import {Composition} from 'remotion';
import {ExTape} from './ex-tape/Full';
export const Root: React.FC = () => <Composition id="ExTape" component={ExTape} width={1080} height={1920} fps={30} durationInFrames={906} />;
