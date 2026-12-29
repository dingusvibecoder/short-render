import React from 'react';
import {Composition} from 'remotion';
import {Antarctica} from './antarctica/Full';
export const Root: React.FC = () => <Composition id="Antarctica" component={Antarctica} width={1080} height={1920} fps={30} durationInFrames={1245} />;
