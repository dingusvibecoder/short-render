import React from 'react';
import {Composition} from 'remotion';
import {Mom} from './mom/Full';
export const Root: React.FC = () => <Composition id="Mom" component={Mom} width={1080} height={1920} fps={30} durationInFrames={450} />;
