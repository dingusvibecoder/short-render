import React from 'react';
import {Composition} from 'remotion';
import {Buds} from './buds/Full';
export const Root: React.FC = () => <Composition id="Buds" component={Buds} width={1080} height={1920} fps={30} durationInFrames={1076} />;
