import React from 'react';
import {Composition} from 'remotion';
import {ExGrease} from './ex-grease/Full';
export const Root: React.FC = () => <Composition id="ExGrease" component={ExGrease} width={1080} height={1920} fps={30} durationInFrames={1176} />;
