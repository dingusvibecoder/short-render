import React from 'react';
import {Composition} from 'remotion';
import {StGoose} from './st-goose/Full';
export const Root: React.FC = () => <Composition id="StGoose" component={StGoose} width={1080} height={1920} fps={30} durationInFrames={1365} />;
