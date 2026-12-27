import React from 'react';
import {Composition} from 'remotion';
import {ExBlackhole} from './blackhole/Full';
export const Root: React.FC = () => <Composition id="ExBlackhole" component={ExBlackhole} width={1080} height={1920} fps={30} durationInFrames={934} />;
