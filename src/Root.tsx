import React from 'react';
import {Composition} from 'remotion';
import {Scroll} from './scroll/Full';
export const Root: React.FC = () => <Composition id="Scroll" component={Scroll} width={1080} height={1920} fps={30} durationInFrames={1029} />;
