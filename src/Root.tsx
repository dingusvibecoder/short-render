import React from 'react';
import {Composition} from 'remotion';
import {StXwrink} from './st-xwrink/Full';
export const Root: React.FC = () => <Composition id="StXwrink" component={StXwrink} width={1080} height={1920} fps={30} durationInFrames={1066} />;
