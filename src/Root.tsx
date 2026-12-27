import React from 'react';
import {Composition} from 'remotion';
import {Escape} from './escape/Full';
export const Root: React.FC = () => <Composition id="Escape" component={Escape} width={1080} height={1920} fps={30} durationInFrames={1013} />;
