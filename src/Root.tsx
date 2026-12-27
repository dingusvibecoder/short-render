import React from 'react';
import {Composition} from 'remotion';
import {Hump} from './hump/Full';
export const Root: React.FC = () => <Composition id="Hump" component={Hump} width={1080} height={1920} fps={30} durationInFrames={1112} />;
