import React from 'react';
import {Composition} from 'remotion';
import {ExSpinstop} from './ex-spinstop/Full';
export const Root: React.FC = () => <Composition id="ExSpinstop" component={ExSpinstop} width={1080} height={1920} fps={30} durationInFrames={1114} />;
