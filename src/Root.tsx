import React from 'react';
import {Composition} from 'remotion';
import {Fold} from './fold/Full';
export const Root: React.FC = () => <Composition id="Fold" component={Fold} width={1080} height={1920} fps={30} durationInFrames={704} />;
