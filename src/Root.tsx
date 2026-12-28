import React from 'react';
import {Composition} from 'remotion';
import {ExPopcorn} from './ex-popcorn/Full';
export const Root: React.FC = () => <Composition id="ExPopcorn" component={ExPopcorn} width={1080} height={1920} fps={30} durationInFrames={1018} />;
