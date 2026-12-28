import React from 'react';
import {Composition} from 'remotion';
import {ExBphone} from './ex-bphone/Full';
export const Root: React.FC = () => <Composition id="ExBphone" component={ExBphone} width={1080} height={1920} fps={30} durationInFrames={1032} />;
